
# RetailMind AI — System Architecture

## 1. Project Overview

RetailMind AI is an AI-powered retail analytics and decision-support platform that combines business intelligence, machine learning, forecasting, inventory optimization, multi-agent orchestration, and Retrieval-Augmented Generation (RAG).

The platform allows users to explore historical retail performance, understand customer segments, evaluate product demand forecasts, identify inventory risks, and interact with an AI-powered retail assistant.

## 2. Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| UI and Charts | Recharts, Lucide React |
| Backend | Python, FastAPI |
| Data Processing | Pandas, NumPy, PyArrow |
| Machine Learning | Scikit-learn |
| Time-Series Forecasting | ARIMA, SARIMA |
| Agent Orchestration | LangGraph |
| LLM Integration | Groq API |
| Language Model | openai/gpt-oss-20b |
| RAG Framework | Custom RAG pipeline |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Data Storage | CSV, Parquet |
| Frontend API Communication | Axios |

## 3. High-Level Architecture

```text
                 USER
                   |
                   v
          REACT DASHBOARD
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
    Overview     Sales     Customers
       |
       +-----------+-----------+
                   |
                   v
          FASTAPI BACKEND
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   Analytics   Forecasting  Inventory
    Router       Router      Router
       |           |           |
       v           v           v
  Analytics    Forecasting  Inventory
   Engine        Agent        Agent
       |           |           |
       +-----------+-----------+
                   |
                   v
          PROCESSED DATASETS


             AI ASSISTANT
                   |
                   v
          ASSISTANT API ROUTER
                   |
                   v
          LANGGRAPH WORKFLOW
                   |
                   v
          SUPERVISOR / ROUTER
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   Analytics  Forecasting  Inventory
    Agent        Agent       Agent
                   |
                   v
              KNOWLEDGE
                 / RAG
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   Document     Embedding    ChromaDB
    Loader       Engine      Retrieval
                   |
                   v
              GROQ LLM
                   |
                   v
             FINAL ANSWER
                   |
                   v
             REACT UI
```

## 4. Backend Architecture

Backend entry point:

`apps/api/main.py`

The FastAPI application exposes the following API modules:

| Router | Responsibility |
|---|---|
| Analytics | Business overview and sales analytics |
| Customers | Customer segmentation and spending analysis |
| Forecasting | Model performance and demand forecast information |
| Inventory | Inventory risk and replenishment recommendations |
| Assistant | Natural-language interaction with RetailMind AI |

API prefix:

`/api/v1`

### Python package structure

`src/retailmind/`

#### Agents

`src/retailmind/agents/`

- `graph.py` — LangGraph workflow and agent orchestration.
- `supervisor.py` — Determines which specialist should handle a query.
- `state.py` — Shared workflow state.
- `forecasting_agent.py` — Answers forecasting-related questions.
- `inventory_agent.py` — Answers inventory-related questions.

#### GenAI

`src/retailmind/genai/`

- `analytics_assistant.py` — Analytics response formatting and assistance.
- `analytics_engine.py` — Business analytics operations.
- `context_builder.py` — Builds relevant context for answering queries.
- `conversation.py` — Conversation handling.
- `groq_client.py` — Groq API integration.
- `query_router.py` — Query classification and routing.
- `retail_analyst.py` — Retail-focused analytical assistance.

#### RAG

`src/retailmind/rag/`

- `document_loader.py` — Loads supported knowledge-base documents.
- `embedding_engine.py` — Generates text embeddings.
- `rag_pipeline.py` — Coordinates retrieval and LLM-based answering.
- `vector_store.py` — ChromaDB integration and similarity search.

## 5. Multi-Agent Workflow

RetailMind AI uses a supervisor-based workflow to direct user questions to appropriate specialist agents.

### Workflow

1. The user submits a natural-language question.
2. The supervisor/router identifies the relevant query category.
3. The LangGraph workflow directs the request to the appropriate specialist.
4. The specialist retrieves relevant business data or knowledge.
5. The response is generated and returned to the user.

### Specialist responsibilities

| Agent | Responsibility |
|---|---|
| Analytics | Business metrics, sales, products and customer performance |
| Forecasting | Demand forecasting and model evaluation |
| Inventory | Stock risks and replenishment recommendations |
| Knowledge/RAG | Retrieves relevant information from the knowledge base |

The current routing architecture uses deterministic query classification and workflow orchestration rather than relying on an autonomous LLM planner.

## 6. Machine Learning and Analytics

### Business Analytics

The analytics engine processes historical transaction data to calculate:

- Total merchandise sales value.
- Invoice counts.
- Product performance.
- Country-wise sales.
- Customer spending.
- Customer segment performance.

### Customer Segmentation

Customer segmentation uses RFM (Recency, Frequency, Monetary) analysis.

K-Means clustering is applied to transformed and standardized customer features to identify meaningful customer groups.

The four business-oriented segments are:

- High-Value Loyal
- At-Risk Valuable
- Recent Developing
- Inactive Low-Value

### Demand Forecasting

The forecasting pipeline evaluates:

- ARIMA
- SARIMA
- Naive baseline

Model selection uses expanding rolling-origin validation with four validation windows of eight weeks each.

Evaluation metrics include:

- MAE
- RMSE
- WAPE

The validated model leaderboard is used to identify suitable forecasting models for selected products.

### Inventory Optimization

Inventory recommendations combine forecast demand with stock and supplier parameters.

The system calculates:

- Forecast daily demand.
- Safety stock.
- Reorder point.
- Recommended replenishment quantity.
- Estimated procurement cost.
- Inventory risk classification.

Inventory stock levels, supplier lead times and costs are synthetic demonstration inputs, not live operational data.

## 7. Retrieval-Augmented Generation (RAG)

The RAG subsystem enables the assistant to retrieve information from a knowledge base before generating an answer.

### RAG pipeline

```text
Knowledge Base Documents
          |
          v
     Document Loader
          |
          v
    Text Processing
          |
          v
    Embedding Model
          |
          v
       ChromaDB
          |
          v
     User Question
          |
          v
   Similarity Retrieval
          |
          v
   Retrieved Context
          |
          v
       Groq LLM
          |
          v
    Grounded Answer
```

### Main components

- Document loading and text chunking.
- Sentence Transformer embeddings.
- Persistent ChromaDB vector storage.
- Similarity-based context retrieval.
- Context-aware LLM response generation.
- Abstention when sufficiently relevant information is unavailable.

The knowledge base is located at:

`data/knowledge_base/retail_policy.txt`

The vector database is generated locally under:

`data/vector_db/`

The vector database is excluded from GitHub and can be rebuilt from the knowledge-base documents.

## 8. Frontend Architecture

Frontend directory:

`apps/web/`

The React dashboard contains six primary pages:

| Page | Function |
|---|---|
| Overview | Business KPIs and country performance |
| Sales | Sales analysis |
| Customers | Customer segmentation and spending |
| Forecasting | Forecasting performance |
| Inventory | Inventory risks and replenishment |
| AI Assistant | Natural-language business interaction |

### Frontend structure

```text
apps/web/src/
|
+-- components/
|   +-- CountrySalesChart.jsx
|   +-- StatCard.jsx
|
+-- layouts/
|   +-- DashboardLayout.jsx
|   +-- Sidebar.jsx
|
+-- pages/
|   +-- Overview.jsx
|   +-- Sales.jsx
|   +-- Customers.jsx
|   +-- Forecasting.jsx
|   +-- Inventory.jsx
|   +-- Assistant.jsx
|
+-- services/
    +-- api.js
    +-- retailmindService.js
```

The frontend communicates with the FastAPI backend through Axios-based service functions.

## 9. Data Architecture

The project separates source data, processed datasets, synthetic inputs, and knowledge-base documents.

```text
data/
|
+-- raw/
|   +-- uci/
|
+-- processed/
|   +-- retail_transactions.parquet
|   +-- retail_transactions_deduplicated.parquet
|   +-- customer_segments.parquet
|   +-- forecast_based_inventory_recommendations.csv
|   +-- inventory_optimization_results.csv
|
+-- synthetic/
|   +-- inventory_data.csv
|
+-- knowledge_base/
|   +-- retail_policy.txt
|
+-- vector_db/
```

Parquet is used for efficient storage and retrieval of processed transaction data.

CSV files store selected model outputs, recommendations and inventory information.

## 10. Important Data Limitations

- The retail transaction dataset covers December 2009 to December 2011.
- December 2011 contains partial-month data.
- Customer IDs are missing for a portion of transactions.
- Customer segmentation and customer-level analysis use identified customers only.
- Merchandise sales value should not be interpreted as verified net revenue or profit.
- Inventory stock, supplier lead times and procurement costs are synthetic demonstration inputs.
- Forecasting validation results represent historical rolling-origin evaluation, not a guarantee of future accuracy.
- The platform is a demonstration and decision-support system, not a live retail ERP integration.

## 11. Execution Flow

1. Process and validate the source retail dataset.
2. Generate customer segmentation and forecasting outputs.
3. Prepare inventory demonstration inputs and recommendations.
4. Ingest knowledge-base documents into the vector database.
5. Start the FastAPI backend.
6. Start the React frontend.
7. Explore analytics, forecasts, inventory recommendations and AI Assistant responses.

---

**RetailMind AI** combines traditional machine learning, business analytics, LLM integration, RAG and multi-agent orchestration in a unified retail decision-support application.
