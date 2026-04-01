# The Foreman: Multi-Agent Industrial Supervisor

A sophisticated hierarchical multi-agent system designed for industrial monitoring of Coldrooms and Physical Refinery Tanks. This project integrates cutting-edge AI orchestration with real-time sensor analysis.

## 🚀 Key Features

*   **Hierarchical Agent Architecture:** Built with **LangGraph**, using a "Super Agent" router that coordinates with specialized domain supervisors.
*   **Real-time Dashboard:** A high-end React/Vite dashboard featuring dynamic model highlighting and operational status feeds.
*   **Deep Learning Integration:** Seamlessly pipes live PostgreSQL sensor data into custom **LSTM Autoencoder** models hosted on Hugging Face Spaces for sub-second anomaly detection.
*   **Intelligent Reporting:** Uses **Groq (Llama-3.3-70b)** to translate complex reconstruction errors and threshold breaches into human-readable industrial reports.

## 🛠️ Technology Stack

*   **Frontend:** React 18, Vite, Tailwind CSS v4, Lucide Icons.
*   **Inference Engine:** Groq LPU™ (Llama-3.3-70b-versatile).
*   **Orchestration:** LangChain, LangGraph.
*   **API Framework:** FastAPI, Uvicorn.
*   **Data Layer:** PostgreSQL (psycopg2), Hugging Face Endpoint API.
*   **Models:** LSTM-based Anomaly Detection (Coldrooms 1-9 & Refinery Tanks).

## 📂 Project Structure

```bash
├── backend/
│   ├── main.py        # FastAPI Gateway
│   ├── agents.py      # LangGraph Orchestration & Agent Logic
│   ├── tools.py       # Python Tools for DB & HF Connections
│   ├── database.py    # PostgreSQL Fetcher & Normalization
│   └── requirements.txt
├── frontend/
│   ├── src/           # React Components & Dashboard UI
│   ├── vite.config.js
│   └── tailwind.config.ts
└── README.md
```

## ⚙️ Setup & Installation

### Backend Setup
1.  Navigate to `backend/` and create a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Or .venv\Scripts\activate on Windows
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Configure `.env` with:
    *   `GROQ_API_KEY`
    *   `POSTGRES_URI`

### Frontend Setup
1.  Navigate to `frontend/`:
    ```bash
    npm install
    npm run dev
    ```

## 🧠 System Logic (nThe n8n Echo Pipeline)
This system mirrors an advanced n8n workflow. It pulls the bulk state of the facility from SQL, runs a batch prediction on the LSTM models to ensure temporal consistency, and then uses the "Specialist Agent" to filter and report exactly what the operator requested.

---
Developed as a production-grade industrial monitoring solution.
