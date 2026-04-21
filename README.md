# 🚀 GenAI Boilerplate

This repository is a lightweight starter template for building Generative AI applications. It features a **Streamlit** frontend, a dedicated **service layer**, and a local **Retrieval-Augmented Generation (RAG)** workflow.

> **Note:** This is a boilerplate designed for rapid prototyping, not a production-ready application. It uses a mock response flow by default, and the current starter expects an `LLM_API_KEY` in `.env` so developers can later swap in a real provider with minimal changes.

## 📦 Features

- **Minimalist UI:** Chat-style interface powered by Streamlit.
- **Decoupled Architecture:** Logic is separated into a service layer (`service.py`) for easy provider swapping.
- **Local RAG Pattern:** In-memory vector search using FAISS and HuggingFace embeddings.
- **Config-Driven:** Centralized settings via `config.json`.
- **Environment Ready:** Pre-configured `.gitignore` and `.env` templates for secret management.

---

## 📂 Project Structure

```text
genai-boilerplate/
├── .streamlit/
│   └── config.toml          # Streamlit theme and UI settings
├── app.py                   # Frontend: Chat UI and RAG sidebar logic
├── service.py               # Logic: LLM orchestration and RAG retrieval
├── config.json              # App settings (Model params, temperatures)
├── .env.example             # Template for local environment variables
├── .env                     # Local secrets (API keys for future integration)
├── .gitignore               # Excludes venv, secrets, and __pycache__
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

---

## 🛠️ Getting Started

### 1. Prerequisites
- **Python 3.9+**
- **pip** (Python package manager)

### 2. Installation
Clone the repository and navigate to the project root:
```bash
git clone <your-repo-url>
cd genai-boilerplate
```

### 3. Environment Setup
Create and activate a virtual environment to isolate dependencies:

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration & Secrets

1.  **Application Settings:** Modify `config.json` to adjust non-sensitive parameters like `model_name` or `temperature`.
2.  **API Keys:** While the current version uses mock data, you can prepare for live integration by creating a `.env` file:
    ```bash
    # Example .env content
    LLM_API_KEY=your_key_here
    ```

---

## 🚀 Running the App

Launch the development server:
```bash
streamlit run app.py
```
The app will be available at `http://localhost:8501`.

### Testing the Workflow:
1. **Mock Chat:** Type a message to see the simulated LLM response.
2. **RAG Ingestion:** Upload a `.txt` file via the sidebar.
3. **Contextual Search:** Toggle **"Enable RAG"** to inject file snippets into the prompt logic.

---

## 🔧 Customization Roadmap

To move from this boilerplate to a functional app, prioritize these steps:
1.  **Wire the LLM:** Replace the `generate_response` mock in `service.py` with a real SDK call (e.g., `openai`, `google-generativeai`).
2.  **Expand Ingestion:** Add `pypdf` to `requirements.txt` and update the file uploader in `app.py` to support PDF documents.
3.  **Persistence:** Transition from a local FAISS index to a managed vector store (e.g., Pinecone, Weaviate) if scaling beyond local files.

---

## 📝 Troubleshooting
- **ModuleNotFoundError:** Ensure your virtual environment is active (`venv`) before running the app.
- **Empty RAG Results:** Ensure the uploaded `.txt` file contains sufficient text for chunking and that the RAG toggle is active.
