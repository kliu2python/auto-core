import os
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from app.engine.rag_engine import RAGEngine
import colorama
from colorama import Fore, Style

colorama.init()

def main():
    print(f"{Fore.CYAN}=== Industrial RAG Engine (Nomic + 397B) ==={Style.RESET_ALL}")
    
    engine = RAGEngine(knowledge_dir="knowledge", storage_dir="./storage")
    
    if not (Path("./storage") / "docstore.json").exists():
        print(f"{Fore.YELLOW}Indexing knowledge base...{Style.RESET_ALL}")
        engine.build_index()
    else:
        engine.load_index()

    while True:
        query = input(f"\n{Fore.WHITE}Question: {Style.RESET_ALL}")
        if query.lower() == 'q': break
            
        print(f"{Fore.MAGENTA}Thinking...{Style.RESET_ALL}")
        res = engine.query(query, top_n=3)
        
        print(f"\n{Fore.GREEN}=== AI RESPONSE ==={Style.RESET_ALL}")
        print(f"{Fore.WHITE}{res['answer']}{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}=== SOURCES ==={Style.RESET_ALL}")
        for i, ns in enumerate(res['sources']):
            node = ns.node
            print(f"[{i+1}] {node.metadata.get('file_path')} > {node.metadata.get('Header 1', 'Root')}")

if __name__ == "__main__":
    main()
