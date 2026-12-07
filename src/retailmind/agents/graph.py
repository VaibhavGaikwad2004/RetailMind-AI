
import logging
from typing import Any, Callable

from langgraph.graph import StateGraph, START, END

from src.retailmind.agents.state import RetailMindState
from src.retailmind.agents.supervisor import RetailMindSupervisor
from src.retailmind.agents.forecasting_agent import ForecastingAgent
from src.retailmind.agents.inventory_agent import InventoryAgent

from src.retailmind.genai.analytics_assistant import AnalyticsAssistant
from src.retailmind.rag.rag_pipeline import RAGPipeline


logger = logging.getLogger(__name__)


class RetailMindGraph:

    def __init__(self):

        self.supervisor = RetailMindSupervisor()
        self.analytics_formatter = AnalyticsAssistant

        self.forecasting_agent = ForecastingAgent()
        self.inventory_agent = InventoryAgent()

        self.rag = RAGPipeline()

        if self.rag.vector_store.get_document_count() == 0:
            self.rag.ingest_document(
                "data/knowledge_base/retail_policy.txt"
            )

        self.workflow = self.build_graph()

    # -----------------------------------------
    # SAFE AGENT EXECUTION
    # -----------------------------------------

    def safe_execute(
        self,
        agent_name: str,
        operation: Callable[[], Any],
        fallback_message: str,
    ):

        try:

            response = operation()

            return {
                "response": response,
                "agent_name": agent_name,
            }

        except Exception:

            logger.exception(
                "%s failed while processing a request.",
                agent_name,
            )

            return {
                "response": fallback_message,
                "agent_name": agent_name,
                "error": "Agent execution failed.",
            }

    # -----------------------------------------
    # SUPERVISOR
    # -----------------------------------------

    def supervisor_node(self, state: RetailMindState):

        try:

            result = self.supervisor.route(state)

            update = {
                "intent": result["intent"],
                "agent_name": result["agent_name"],
                "analytics_data": result.get("analytics_data"),
            }

            if result.get("error"):
                update["response"] = result["error"]

            return update

        except Exception:

            logger.exception("Supervisor failed while routing a request.")

            return {
                "response": "RetailMind could not route your request.",
                "error": "Supervisor execution failed.",
                "agent_name": "none",
            }

    # -----------------------------------------
    # ANALYTICS AGENT
    # -----------------------------------------

    def analytics_agent(self, state: RetailMindState):

        intent = state.get("intent")
        data = state.get("analytics_data")

        formatters = {
            "business_overview":
                self.analytics_formatter.format_business_overview,

            "country_performance":
                self.analytics_formatter.format_country_performance,

            "top_products":
                self.analytics_formatter.format_top_products,
        }

        formatter = formatters.get(intent)

        if formatter is None:
            return {
                "response": "Unsupported analytics request.",
                "error": "Unsupported analytics intent.",
            }

        return self.safe_execute(
            "analytics_agent",
            lambda: formatter(data),
            "The analytics assistant encountered an error.",
        )

    # -----------------------------------------
    # CUSTOMER AGENT
    # -----------------------------------------

    def customer_agent(self, state: RetailMindState):

        intent = state.get("intent")
        data = state.get("analytics_data")

        formatters = {
            "top_customers":
                self.analytics_formatter.format_top_customers,

            "customer_segments":
                self.analytics_formatter.format_customer_segments,
        }

        formatter = formatters.get(intent)

        if formatter is None:
            return {
                "response": "Unsupported customer analytics request.",
                "error": "Unsupported customer intent.",
            }

        return self.safe_execute(
            "customer_agent",
            lambda: formatter(data),
            "The customer analytics assistant encountered an error.",
        )

    # -----------------------------------------
    # FORECASTING AGENT
    # -----------------------------------------

    def forecasting_node(self, state: RetailMindState):

        return self.safe_execute(
            "forecasting_agent",
            lambda: self.forecasting_agent.answer(
                state.get("question", "")
            ),
            "The forecasting assistant encountered an error.",
        )

    # -----------------------------------------
    # INVENTORY AGENT
    # -----------------------------------------

    def inventory_node(self, state: RetailMindState):

        return self.safe_execute(
            "inventory_agent",
            lambda: self.inventory_agent.answer(
                state.get("question", "")
            ),
            "The inventory assistant encountered an error.",
        )

    # -----------------------------------------
    # KNOWLEDGE AGENT
    # -----------------------------------------

    def knowledge_agent(self, state: RetailMindState):

        question = state.get("question", "")

        def generate_answer():

            result = self.rag.ask(question)

            if isinstance(result, dict):
                return result.get(
                    "answer",
                    "No relevant answer was retrieved."
                )

            return result

        return self.safe_execute(
            "knowledge_agent",
            generate_answer,
            "The knowledge assistant encountered an error.",
        )

    # -----------------------------------------
    # CONDITIONAL ROUTING
    # -----------------------------------------

    @staticmethod
    def route_to_agent(state: RetailMindState):

        if state.get("error"):
            return END

        return state.get("agent_name", END)

    # -----------------------------------------
    # BUILD LANGGRAPH
    # -----------------------------------------

    def build_graph(self):

        builder = StateGraph(RetailMindState)

        builder.add_node("supervisor", self.supervisor_node)
        builder.add_node("analytics_agent", self.analytics_agent)
        builder.add_node("customer_agent", self.customer_agent)
        builder.add_node("forecasting_agent", self.forecasting_node)
        builder.add_node("inventory_agent", self.inventory_node)
        builder.add_node("knowledge_agent", self.knowledge_agent)

        builder.add_edge(START, "supervisor")

        builder.add_conditional_edges(
            "supervisor",
            self.route_to_agent,
            {
                "analytics_agent": "analytics_agent",
                "customer_agent": "customer_agent",
                "forecasting_agent": "forecasting_agent",
                "inventory_agent": "inventory_agent",
                "knowledge_agent": "knowledge_agent",
                END: END,
            }
        )

        for node in [
            "analytics_agent",
            "customer_agent",
            "forecasting_agent",
            "inventory_agent",
            "knowledge_agent",
        ]:
            builder.add_edge(node, END)

        return builder.compile()

    # -----------------------------------------
    # PUBLIC INTERFACE
    # -----------------------------------------

    def ask(self, question: str):

        if not isinstance(question, str) or not question.strip():
            return "Please enter a valid business question."

        try:

            result = self.workflow.invoke({
                "question": question.strip()
            })

            return result.get(
                "response",
                "RetailMind could not generate a response."
            )

        except Exception:

            logger.exception(
                "RetailMind graph failed while processing a request."
            )

            return (
                "RetailMind encountered an unexpected error. "
                "Please try again."
            )
