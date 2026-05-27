import os
import json
import re
import time
from typing import List, Dict, Any, Optional
from pathlib import Path

from llama_index.core import (
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
    Document,
    Settings,
    QueryBundle
)
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import IndexNode, TextNode, NodeWithScore, MetadataMode
from llama_index.core.retrievers import RecursiveRetriever, BaseRetriever
from llama_index.core.postprocessor import LLMRerank
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama as OllamaLLM
from llama_index.llms.openai_like import OpenAILike
from langchain_text_splitters import MarkdownHeaderTextSplitter
from rank_bm25 import BM25Okapi

from app.core.config import AI_CHAT_MODEL, client as global_client

class BM25Retriever(BaseRetriever):
    """Custom BM25 Retriever to bypass C++ build dependencies."""
    def __init__(self, nodes: List[TextNode], top_k: int = 5, callback_manager: Any = None):
        super().__init__(callback_manager=callback_manager)
        self.nodes = nodes
        self.top_k = top_k
        self.corpus = [self._tokenize(node.get_content()) for node in nodes]
        self.bm25 = BM25Okapi(self.corpus)

    def _tokenize(self, text: str):
        return re.findall(r"\w+", text.lower())

    def _retrieve(self, query_bundle: QueryBundle) -> List[NodeWithScore]:
        query_tokens = self._tokenize(query_bundle.query_str)
        scores = self.bm25.get_scores(query_tokens)
        top_n_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:self.top_k]
        results = []
        for i in top_n_idx:
            if scores[i] > 0:
                results.append(NodeWithScore(node=self.nodes[i], score=float(scores[i])))
        return results

class RAGEngine:
    _instance = None
    _is_initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(RAGEngine, cls).__new__(cls)
        return cls._instance

    def __init__(
        self, 
        knowledge_dir: str = "knowledge", 
        storage_dir: str = "./storage",
        llm_model: str = AI_CHAT_MODEL,
        embed_model: str = "nomic-embed-text:latest",
        embed_base_url: str = "http://10.133.13.194:11434"
    ):
        if RAGEngine._is_initialized:
            return
            
        self.knowledge_dir = Path(knowledge_dir)
        self.storage_dir = Path(storage_dir)
        
        # 1. Primary LLM (LiteLLM Server)
        self.main_llm = OpenAILike(
            model=llm_model, 
            api_key=global_client.api_key, 
            api_base=str(global_client.base_url).rstrip("/"),
            is_chat_model=True,
            timeout=60.0
        )
        Settings.llm = self.main_llm
        
        # 2. Embedding (Local Ollama Server)
        Settings.embed_model = OllamaEmbedding(
            model_name=embed_model,
            base_url=embed_base_url,
            timeout=20.0
        )
        
        self.index = None
        self._bm25_cache = None
        RAGEngine._is_initialized = True
        
    def _load_and_split_markdown(self) -> List[Document]:
        headers_to_split_on = [("#", "H1"), ("##", "H2"), ("###", "H3"), ("####", "H4")]
        splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
        all_docs = []
        md_files = list(self.knowledge_dir.rglob("*.md"))
        print(f"[*] Scanning {len(md_files)} markdown files...")
        
        for md_file in md_files:
            try:
                content = md_file.read_text(encoding="utf-8")
                chunks = splitter.split_text(content)
                for chunk in chunks:
                    h_path = []
                    for i in range(1, 5):
                        h = chunk.metadata.get(f"H{i}")
                        if h: h_path.append(h)
                    
                    section_path = " > ".join(h_path)
                    if len(section_path) > 300:
                        section_path = section_path[:140] + "..." + section_path[-140:]

                    metadata = {
                        "file": str(md_file.name),
                        "section": section_path
                    }
                    
                    doc = Document(text=chunk.page_content, metadata=metadata)
                    doc.excluded_embed_metadata_keys = ["file", "section"]
                    all_docs.append(doc)
            except Exception as e:
                print(f"[!] Error loading {md_file}: {e}")
        return all_docs

    def build_index(self):
        docs = self._load_and_split_markdown()
        if not docs: return
        
        parent_splitter = SentenceSplitter(chunk_size=800, chunk_overlap=80)
        child_splitter = SentenceSplitter(chunk_size=200, chunk_overlap=20)
        
        all_nodes = []
        for doc in docs:
            p_nodes = parent_splitter.get_nodes_from_documents([doc])
            for p_node in p_nodes:
                p_node.excluded_embed_metadata_keys = ["file", "section"]
                all_nodes.append(p_node)
                c_nodes = child_splitter.get_nodes_from_documents([p_node])
                for c_node in c_nodes:
                    c_node.excluded_embed_metadata_keys = ["file", "section"]
                    all_nodes.append(IndexNode.from_text_node(c_node, p_node.node_id))
        
        self.index = VectorStoreIndex(all_nodes)
        self.index.storage_context.persist(persist_dir=str(self.storage_dir))
        print(f"[+] Index built with {len(all_nodes)} nodes.")

    def load_index(self):
        if (self.storage_dir / "docstore.json").exists():
            storage_context = StorageContext.from_defaults(persist_dir=str(self.storage_dir))
            self.index = load_index_from_storage(storage_context)
            print("[+] Index loaded from storage.")
        else:
            self.build_index()

    def query(self, query_str: str, top_n=3, retrieve_only=False):
        if not self.index: self.load_index()
        
        if not self._bm25_cache:
            print("[*] Initializing BM25 index...")
            nodes = [node for node in self.index.docstore.docs.values() if isinstance(node, TextNode)]
            self._bm25_cache = BM25Retriever(nodes, top_k=10)
        
        print(f"[*] Processing Query: '{query_str}'")
        vector_nodes = self.index.as_retriever(similarity_top_k=10).retrieve(query_str)
        bm25_nodes = self._bm25_cache.retrieve(query_str)
        
        all_retrieved = vector_nodes + bm25_nodes
        unique_parent_nodes = {}
        for ns in all_retrieved:
            node = ns.node
            parent_id = node.index_id if isinstance(node, IndexNode) else node.node_id
            if parent_id not in unique_parent_nodes:
                unique_parent_nodes[parent_id] = self.index.docstore.get_node(parent_id)
        
        final_nodes = [NodeWithScore(node=n, score=1.0) for n in unique_parent_nodes.values()]
        if not final_nodes: return {"answer": "No relevant info found.", "sources": []}

        if retrieve_only:
            print("[*] Retrieve-only mode: Skipping reranking and generation.")
            return {"answer": "N/A", "sources": final_nodes[:top_n]}

        print(f"[*] Reranking Phase: Using 397B...")
        try:
            reranker = LLMRerank(choice_batch_size=5, top_n=top_n)
            reranked_nodes = reranker.postprocess_nodes(final_nodes, query_bundle=QueryBundle(query_str))
            
            context_chunks = []
            for n in reranked_nodes:
                src = n.node.metadata.get('file', 'unknown')
                sec = n.node.metadata.get('section', 'root')
                context_chunks.append(f"--- Source: {src} | Section: {sec} ---\n{n.node.get_content()}")
            
            context_str = "\n\n".join(context_chunks)
            prompt = f"You are a professional Fortinet Technical Assistant.\nBase your answer STRICTLY on the provided context.\n\nCONTEXT:\n{context_str}\n\nUSER QUESTION: {query_str}\n\nANSWER:"
            
            print(f"[*] Generating human-like response...")
            response = self.main_llm.complete(prompt)
            return {"answer": str(response), "sources": reranked_nodes}
        except Exception as e:
            print(f"[!] Reranking/Generation failed: {e}")
            return {"answer": "Error during generation.", "sources": final_nodes[:top_n]}

if __name__ == "__main__":
    engine = RAGEngine()
    engine.load_index()
    res = engine.query("how to setup realm in fic?")
    print("\nANSWER:\n", res["answer"])
