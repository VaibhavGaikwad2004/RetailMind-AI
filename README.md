# RetailMind AI

### AI-Powered Retail Intelligence & Decision Support Platform

RetailMind AI is an end-to-end retail intelligence platform combining Machine Learning, time-series forecasting, Generative AI, Retrieval-Augmented Generation (RAG), and supervisor-based multi-agent orchestration to support retail business decisions.

It transforms historical retail transactions into actionable insights for business performance analysis, customer segmentation, product demand forecasting, and inventory replenishment.

---

## Project Demo

[▶ Watch RetailMind AI Dashboard Walkthrough](docs/demo/RetailMind-AI-Demo.mp4)

This screen recording demonstrates all six dashboard modules:

- Business Overview
- Sales Analytics
- Customer Segmentation
- Demand Forecasting
- Inventory Optimization
- AI Assistant

---

## Project Highlights

- **Business Intelligence:** Analyze merchandise sales, invoices, products, and country-level performance.
- **Customer Segmentation:** Apply RFM analysis and K-Means clustering to identify valuable customer groups.
- **Demand Forecasting:** Evaluate ARIMA, SARIMA, and Naive baseline models using rolling-origin validation.
- **Inventory Optimization:** Calculate safety stock, reorder points, stock coverage, and replenishment quantities.
- **Multi-Agent AI:** Use LangGraph to route questions to specialized analytics, forecasting, and inventory agents.
- **Generative AI:** Interact with retail analytics using natural-language questions through Groq.
- **RAG:** Retrieve relevant knowledge-base information using Sentence Transformers and ChromaDB.
- **Interactive Dashboard:** Explore insights through a React-based web application.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React 19, Vite |
| Styling | Tailwind CSS |
| Visualization | Recharts |
| Icons | Lucide React |
| Routing | React Router |
| API Communication | Axios |
| Backend | Python, FastAPI |
| Data Processing | Pandas, NumPy, PyArrow |
| Machine Learning | Scikit-learn |
| Forecasting | ARIMA, SARIMA |
| Agent Orchestration | LangGraph |
| LLM Integration | Groq API |
| Language Model | GPT-OSS-20B |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Data Storage | Parquet, CSV |

---

## System Architecture

```text
                         USER
                           |
                           v
                    REACT DASHBOARD
                           |
                           v
                      FASTAPI API
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
         Analytics     Forecasting    Inventory
          Router         Router        Router
             |             |             |
             v             v             v
         Analytics     Forecasting    Inventory
          Engine         Agent         Agent
             |             |             |
             +-------------+-------------+
                           |
                           v
                     PROCESSED DATA


                      AI ASSISTANT
                           |
                           v
                     ASSISTANT API
                           |
                           v
                       LANGGRAPH
                           |
                           v
                 DETERMINISTIC SUPERVISOR
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
         Analytics     Forecasting    Inventory
           Agent          Agent         Agent
                           |
                           v
                      RAG PIPELINE
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
         Documents     Embeddings     ChromaDB
                           |
                           v
                        GROQ LLM
                           |
                           v
                      FINAL ANSWER
```

The supervisor uses deterministic query classification and routing to direct requests to specialized components. The architecture is not an autonomous LLM planning loop.

For a detailed explanation, see [System Architecture](docs/architecture.md).

---

## Machine Learning Components

### 1. Customer Segmentation

Customer segmentation uses Recency, Frequency, and Monetary (RFM) analysis.

**Workflow:**

1. Calculate customer-level RFM features.
2. Apply log transformation to reduce feature skewness.
3. Standardize transformed features.
4. Apply K-Means clustering.
5. Map clusters to business-oriented customer segments.

**Identified customer segments:**

| Segment | Customers |
|---|---:|
| High-Value Loyal | 1,191 |
| At-Risk Valuable | 1,456 |
| Recent Developing | 1,249 |
| Inactive Low-Value | 1,965 |
| **Total** | **5,861** |

Four clusters were selected for business interpretability. K=2 produced the strongest silhouette score among the evaluated configurations. Therefore, K=4 represents a business-oriented segmentation decision rather than the mathematically strongest separation.

### 2. Product Demand Forecasting

The forecasting pipeline evaluates three approaches:

- ARIMA
- SARIMA
- Naive baseline

**Validation methodology:**

- Four expanding rolling-origin validation windows.
- Eight weeks per validation window.
- Model selection using average WAPE.
- Evaluation using MAE, RMSE, and WAPE.

**Selected model performance:**

| Product | Selected Model | MAE | RMSE | WAPE |
|---|---|---:|---:|---:|
| 22423 | ARIMA | 70.879 | 82.265 | 31.951% |
| 47566 | Naive | 142.781 | 171.946 | 37.834% |
| 84879 | SARIMA | 359.760 | 540.841 | 47.009% |
| 85099B | ARIMA | 363.787 | 491.522 | 35.307% |
| 85123A | SARIMA | 288.651 | 357.462 | 46.965% |

These results represent historical rolling validation, not a guarantee of future forecast accuracy.

### 3. Inventory Optimization

The inventory module combines demand estimates with simulated inventory and supplier parameters.

It calculates:

- Average daily demand.
- Safety stock.
- Lead-time demand.
- Reorder point.
- Target stock.
- Stock coverage.
- Suggested order quantity.
- Estimated procurement cost.

**Safety stock formula:**

```text
Safety Stock = 1.65 × Daily Demand Standard Deviation
               × √Supplier Lead Time
```

Inventory inputs are synthetic demonstration data, not live warehouse or supplier information.

---

## Generative AI and Multi-Agent System

The AI assistant accepts natural-language retail questions and routes them through a LangGraph workflow.

### Specialist responsibilities

| Component | Responsibility |
|---|---|
| Analytics Specialist | Business metrics, sales, products, and customers |
| Forecasting Specialist | Demand forecasts and model performance |
| Inventory Specialist | Inventory risks and replenishment |
| Knowledge/RAG | Retrieves relevant knowledge-base information |

The GenAI integration uses Groq with the configured `openai/gpt-oss-20b` model.

### Retrieval-Augmented Generation

The RAG pipeline:

1. Loads knowledge-base documents.
2. Splits documents into chunks.
3. Generates embeddings using `all-MiniLM-L6-v2`.
4. Stores embeddings in ChromaDB.
5. Retrieves relevant context for a query.
6. Uses retrieved context to generate a grounded response.
7. Abstains when sufficiently relevant information is unavailable.

Knowledge-base location:

```text
data/knowledge_base/
```

The persistent vector database is generated locally:

```text
data/vector_db/
```

---

## Dataset

**Source:** [UCI Online Retail II Dataset](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

The project uses historical online retail transaction records covering December 2009 to December 2011.

### Dataset summary

| Metric | Value |
|---|---:|
| Original records | 1,067,371 |
| Cleaned transaction records | 1,041,670 |
| Deduplicated transaction records | 1,007,913 |
| Merchandise sales value | £19,654,807.53 |
| Unique invoices | 39,573 |
| Unique products | 4,907 |
| Identified customers | 5,861 |
| Countries | 43 |

Merchandise sales value represents the analytical transaction total and should not be interpreted as verified accounting revenue or profit.

The original dataset is not included in this Git repository. Download it from the UCI source and place the required source file in the appropriate `data/raw/` location before running preprocessing workflows.

---

## Project Structure

```text
RetailMind-AI/
│
├── apps/
│   ├── api/
│   │   ├── main.py
│   │   ├── routers/
│   │   │   ├── analytics.py
│   │   │   ├── customers.py
│   │   │   ├── forecasting.py
│   │   │   ├── inventory.py
│   │   │   └── assistant.py
│   │   └── schemas/
│   │
│   └── web/
│       └── src/
│           ├── components/
│           ├── layouts/
│           ├── pages/
│           └── services/
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── synthetic/
│   ├── knowledge_base/
│   └── vector_db/
│
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.md
│   └── demo/
│       └── RetailMind-AI-Demo.mp4
│
├── notebooks/
│
├── reports/
│   ├── day1/
│   └── forecasting/
│
├── scripts/
│   ├── debug/
│   └── manual_checks/
│       ├── unit/
│       ├── integration/
│       ├── evaluation/
│       └── groq_connection_check.py
│
├── src/
│   └── retailmind/
│       ├── agents/
│       ├── genai/
│       └── rag/
│
├── tests/
│   └── __init__.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.13.5 (recommended; Python 3.11+ may work with compatible dependency versions).
- Node.js and npm.
- Git.
- A Groq API key.

### 1. Clone the repository

```bash
git clone https://github.com/VaibhavGaikwad2004/RetailMind-AI.git
cd RetailMind-AI
```

### 2. Create and activate a Python environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

```powershell
Copy-Item .env.example .env
```

Open `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Never commit `.env` or expose API credentials publicly.

### 5. Install frontend dependencies

```powershell
cd apps\web
npm install
cd ..\..
```

### 6. Start the backend

Run from the project root:

```powershell
python -m uvicorn apps.api.main:app --reload --host 127.0.0.1 --port 8000
```

Backend:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the frontend

Open another terminal:

```powershell
cd apps\web
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## API Endpoints

Base URL:

```text
http://127.0.0.1:8000
```

### Analytics

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/analytics/overview` | Business overview |
| GET | `/api/v1/analytics/countries` | Country-level sales |

### Customers

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/customers/segments` | Customer segments |
| GET | `/api/v1/customers/top` | Top customers |

### Forecasting

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/forecasting/performance` | Forecasting model performance |

### Inventory

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/inventory/recommendations` | Replenishment recommendations |
| GET | `/api/v1/inventory/risks` | Inventory risk information |

### AI Assistant

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/assistant/ask` | Ask the AI assistant |
| POST | `/ask` | Standalone assistant endpoint |

### Health

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Health check |

Refer to `/docs` for the live API schemas and complete endpoint documentation.

---

## Example AI Assistant Questions

```text
What is our total business revenue?

Which countries generate the highest sales?

Who are our highest spending customers?

Which products require inventory replenishment?

How accurate are our demand forecasting models?

What does our retail knowledge base say about inventory policies?
```

---

## Validation and Manual Checks

The project includes standalone validation scripts covering analytics, forecasting, inventory agents, LangGraph orchestration, embeddings, RAG retrieval, and response quality.

The scripts are organized under:

```text
scripts/
└── manual_checks/
    ├── unit/
    ├── integration/
    ├── evaluation/
    └── groq_connection_check.py
```

Run individual checks from the project root. For example:

```powershell
python scripts/manual_checks/unit/analytics.py
python scripts/manual_checks/integration/graph.py
python scripts/manual_checks/evaluation/rag_evaluation.py
```

Some checks require local data files, a configured Groq API key, or model initialization.

### Frontend Build Verification

Run from `apps/web`:

```powershell
npm run build
npm run lint
```

---

## Documentation

- [System Architecture](docs/architecture.md)
- [Data Dictionary](docs/data_dictionary.md)

---

## Limitations

- The transaction dataset covers historical activity from 2009–2011.
- December 2011 contains partial-month data.
- Customer identifiers are missing for a portion of transactions.
- Customer-level analysis uses identified customers only.
- Merchandise sales value is not verified accounting revenue or profit.
- Inventory inputs are synthetic demonstration data.
- Forecasting results are historical validation estimates.
- RAG response quality depends on the available knowledge-base documents.
- The platform is a decision-support demonstration and is not integrated with a live retail ERP or warehouse system.

---

## Future Improvements

- Add live retail data and database integration.
- Introduce real inventory and supplier integrations.
- Improve forecasting through additional models and backtesting.
- Add automated model retraining and monitoring.
- Expand the knowledge base and evaluate retrieval quality.
- Add authentication and role-based access control.
- Deploy the platform using cloud infrastructure.
- Add automated CI/CD and production monitoring.

---

## Author

**Vaibhav Gaikwad**

AI/ML Engineering | Data Science | Generative AI | Agentic AI

GitHub: [VaibhavGaikwad2004](https://github.com/VaibhavGaikwad2004)

---

## License

No open-source license has been specified for this project yet. All rights are reserved by the author unless a license is added.
