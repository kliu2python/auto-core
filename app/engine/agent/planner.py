import json
from typing import Optional, List, Dict
from langgraph.graph import StateGraph, END
from app.models.schemas import StrategicPlan
from app.core.config import AI_CHAT_MODEL, client, load_prompt
from .base import AgentState

class Planner:
    @staticmethod
    async def generate(url: str, goal: str, step_count: str = "5", generation_mode: str = "fuzzy", platform: str = "web", platform_config: Optional[str] = None, credentials: Optional[dict] = None, history: Optional[List[Dict[str, str]]] = None, group_id: Optional[int] = None, config_map_id: Optional[int] = None, domain_context: Optional[Dict] = None, regeneration_instruction: Optional[str] = None) -> StrategicPlan:
        relevant_snippets = ""
        lego_registry = ""
        credentials_info = "None provided."
        config_map_info = "None provided."
        platform_info = f"Platform: {platform}"
        if platform_config:
            platform_info += f"\nConfiguration: {platform_config}"
        if platform != "web":
            platform_info += f"\n\nMobile CLI Usage:\n{load_prompt('agent_mobile.md')}"
        
        project_name = "General"
        
        if credentials:
            parts = []
            if credentials.get("u"):
                parts.append(f"Product username: {credentials.get('u')} (password available but hidden).")
            if credentials.get("eu"):
                parts.append(f"OTP mailbox: {credentials.get('eu')} via {credentials.get('pop3') or 'default mail server'} (mailbox password available but hidden).")
            credentials_info = " ".join(parts) if parts else "None provided."

        # Fetch Project and Config Map
        from app.core.database import SessionLocal, MetaTestCase, ComposedTestCase, ConfigMap, Group
        db = SessionLocal()
        if group_id:
            group = db.query(Group).get(group_id)
            if group: project_name = group.name

        if config_map_id:
            cm = db.query(ConfigMap).get(config_map_id)
            if cm and cm.data:
                try:
                    decoded_content = cm.data.decode('utf-8')
                    config_map_info = f"ConfigMap Name: {cm.name}\nContent:\n{decoded_content}"
                except Exception as de:
                    config_map_info = f"ConfigMap Name: {cm.name}\n(Content binary/not decodable: {de})"

        # 1. Fetch Lego blocks from Database (Composed/Meta cases)
        try:
            query = db.query(ComposedTestCase).filter(ComposedTestCase.tags.contains("meta"))
            if group_id:
                query = query.filter(ComposedTestCase.group_id == group_id)
            db_legos = query.all()
            db_list = [f"DB_BLOCK | ID: {l.id} | Name: {l.name} | Goal: {l.goal}" for l in db_legos]
            
            # 2. Fetch Code-defined Actions from Registry (FILTERED by Project Prefix)
            from app.engine.soar.registry import registry
            code_blocks = registry.get_available_blocks()
            
            # Define prefix mapping
            prefixes = []
            if project_name == "FOS": prefixes = ["fgt.", "web.", "core."]
            elif project_name == "FIC": prefixes = ["fic.", "web.", "core."]
            elif project_name == "FTM": prefixes = ["ftm.", "mobile.", "web.", "core."]
            else: prefixes = ["core.", "web."]
            if platform != "web" and "mobile." not in prefixes:
                prefixes.append("mobile.")

            filtered_code_blocks = [b for b in code_blocks if any(b['action'].startswith(p) for p in prefixes)]
            code_list = [f"CODE_ACTION | Action: {b['action']} | Description: {b['description']} | Params: {list(b['parameters'].keys())}" for b in filtered_code_blocks]
            
            lego_registry = f"AVAILABLE BLOCKS FOR PROJECT {project_name}:\n" + "\n".join(db_list + code_list)
        except Exception as e:
            lego_registry = f"Registry fetch partial error: {e}"
        finally:
            db.close()

        if generation_mode == "precise":
            try:
                from app.engine.rag_engine import RAGEngine
                engine = RAGEngine()
                # Increase retrieval depth for better granularity
                search_query = f"[{project_name}] {goal}"
                res = engine.query(search_query, top_n=8, retrieve_only=True)
                context_parts = []
                for ns in res["sources"]:
                    fname = ns.node.metadata.get('file', '').lower()
                    is_relevant = project_name.lower() in fname or "web.md" in fname or "core.md" in fname
                    if is_relevant:
                        context_parts.append(f"Source: {ns.node.metadata.get('file')}\n{ns.node.get_content()}")
                relevant_snippets = "\n\n".join(context_parts)
                # Override step_count for complex RAG tasks
                step_count = "10"
            except Exception as e:
                print(f"RAG Retrieval failed during precise planning: {e}")

        batch_context = ""
        if domain_context:
            batch_context = "\n\n# Batch Planner Grounding Context\n"
            batch_context += "Use this context before relying on general product knowledge. If the context does not support a step, mark it in `assumptions` and lower `confidence`.\n"
            batch_context += json.dumps(domain_context, indent=2, ensure_ascii=False)
        if regeneration_instruction:
            batch_context += f"\n\n# Regeneration Instruction\n{regeneration_instruction}\n"

        prompt = load_prompt("planner.md")\
            .replace("{project_name}", project_name)\
            .replace("{goal}", goal)\
            .replace("{step_count}", str(step_count or "5"))\
            .replace("{knowledge_index}", "")\
            .replace("{relevant_snippets}", relevant_snippets)\
            .replace("{lego_registry}", lego_registry)\
            .replace("{credentials_info}", credentials_info)\
            .replace("{config_map_info}", config_map_info)\
            + batch_context
        
        messages = [
            {"role": "system", "content": "You are a Senior QA Automation Architect. Help the user build a test case by selecting appropriate lego blocks or defining dynamic steps. Ground every step in supplied product docs, config maps, similar cases, or registered blocks when available. Response MUST strictly follow the requested JSON format."},
        ]
        if history:
            messages.extend(history)
        
        messages.append({"role": "user", "content": f"{platform_info}\nURL: {url}\nGOAL: {goal}\n\n{prompt}"})

        response = client.beta.chat.completions.parse(
            model=AI_CHAT_MODEL,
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
                model=AI_CHAT_MODEL,
                messages=[{"role": "system", "content": "Senior QA Architect"}, {"role": "user", "content": prompt}],
                response_format=StrategicPlan,
            )
            return {"plan": response.choices[0].message.parsed}
            
        workflow.add_node("planner", plan_node)
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", END)
        return workflow.compile()
