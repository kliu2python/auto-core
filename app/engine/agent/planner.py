from typing import Optional, List, Dict
from langgraph.graph import StateGraph, END
from app.models.schemas import StrategicPlan
from app.core.config import client, load_prompt
from .base import AgentState

class Planner:
    @staticmethod
    async def generate(url: str, goal: str, step_count: str = "5", generation_mode: str = "fuzzy", credentials: Optional[dict] = None, history: Optional[List[Dict[str, str]]] = None, group_id: Optional[int] = None) -> StrategicPlan:
        relevant_snippets = ""
        lego_registry = ""
        credentials_info = "None provided."
        
        if credentials:
            credentials_info = f"Username: {credentials.get('u')}. (Password is available but hidden in logs for security)."

        # 1. Fetch Lego blocks from Database (Composed/Meta cases)
        from app.core.database import SessionLocal, MetaTestCase, ComposedTestCase
        db = SessionLocal()
        try:
            query = db.query(ComposedTestCase).filter(ComposedTestCase.tags.contains("meta"))
            if group_id:
                query = query.filter(ComposedTestCase.group_id == group_id)
            db_legos = query.all()
            db_list = [f"DB_BLOCK | ID: {l.id} | Name: {l.name} | Goal: {l.goal}" for l in db_legos]
            
            # 2. Fetch Code-defined Actions from Registry
            from app.engine.soar.registry import registry
            code_blocks = registry.get_available_blocks()
            code_list = [f"CODE_ACTION | Action: {b['action']} | Description: {b['description']} | Params: {list(b['parameters'].keys())}" for b in code_blocks]
            
            lego_registry = "AVAILABLE BLOCKS:\n" + "\n".join(db_list + code_list)
        except Exception as e:
            lego_registry = f"Registry fetch partial error: {e}"
        finally:
            db.close()

        if generation_mode == "precise":
            try:
                from app.engine.rag_engine import RAGEngine
                engine = RAGEngine()
                # Use query but only take sources/answer-context
                res = engine.query(goal, top_n=3)
                context_parts = []
                for ns in res["sources"]:
                    context_parts.append(f"Source: {ns.node.metadata.get('file')}\n{ns.node.get_content()}")
                relevant_snippets = "\n\n".join(context_parts)
            except Exception as e:
                print(f"RAG Retrieval failed during precise planning: {e}")

        prompt = load_prompt("planner.md")\
            .replace("{goal}", goal)\
            .replace("{step_count}", str(step_count or "5"))\
            .replace("{knowledge_index}", "")\
            .replace("{relevant_snippets}", relevant_snippets)\
            .replace("{lego_registry}", lego_registry)\
            .replace("{credentials_info}", credentials_info)
        
        messages = [
            {"role": "system", "content": "You are a Senior QA Automation Architect. Help the user build a test case by selecting appropriate lego blocks or defining dynamic steps. Response MUST strictly follow the requested JSON format."},
        ]
        if history:
            messages.extend(history)
        
        messages.append({"role": "user", "content": f"URL: {url}\nGOAL: {goal}\n\n{prompt}"})

        response = client.beta.chat.completions.parse(
            model="fortiai180-multimodal",
            messages=messages,
            response_format=StrategicPlan,
        )
        return response.choices[0].message.parsed

    @staticmethod
    def create_graph(knowledge_provider):
        # Existing LangGraph compilation logic preserved for more complex reasoning
        workflow = StateGraph(AgentState)
        
        async def plan_node(state: AgentState):
            knowledge_idx = knowledge_provider.get_knowledge_index() if hasattr(knowledge_provider, 'get_knowledge_index') else ""
            relevant_snippets = knowledge_provider.get_relevant_knowledge(state['goal']) if hasattr(knowledge_provider, 'get_relevant_knowledge') else ""
            
            prompt = load_prompt("planner.md")\
                .replace("{goal}", state['goal'])\
                .replace("{step_count}", "5")\
                .replace("{knowledge_index}", knowledge_idx)\
                .replace("{relevant_snippets}", relevant_snippets)
            
            response = client.beta.chat.completions.parse(
                model="fortiai180-multimodal",
                messages=[{"role": "system", "content": "Senior QA Architect"}, {"role": "user", "content": prompt}],
                response_format=StrategicPlan,
            )
            return {"plan": response.choices[0].message.parsed}
            
        workflow.add_node("planner", plan_node)
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", END)
        return workflow.compile()
