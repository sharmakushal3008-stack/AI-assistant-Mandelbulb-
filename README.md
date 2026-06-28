# 🤖 AI E-Commerce Shopping Assistant

A state-of-the-art AI-powered customer support assistant and shopping companion for e-commerce queries. This application features a deterministic rule-based planning core combined with an LLM conversational formatter (Gemini/OpenAI) and a highly responsive Streamlit user interface.

---

## ✨ Features

- **Hybrid Planning Architecture**: Intent detection and tool planning are 100% deterministic (rules-based) to guarantee zero hallucinations. LLMs (Gemini/OpenAI) are used strictly to rephrase the final message conversationally.
- **Smart API Key Auto-Detection**: Zero configuration needed. The system auto-detects `GEMINI_API_KEY` or `OPENAI_API_KEY` from your `.env` file, falling back to a local rules engine if none are provided.
- **Dynamic Dark/Light Mode Theme**: Toggle modes instantly from the "Menu" popover with unified color variable mappings (no styling conflicts).
- **Rich E-Commerce Datasets**: Pre-loaded with categories including running shoes, premium watches, backpacks, and wireless headphones.
- **Advanced UI Components**: Features interactive product details cards, shipping timeline badges, comparison metrics side-by-side (with product images), and contextual prompt suggestion chips.
- **Tool Tracing & Logging**: Accessible developer logs and live reasoning panels mapping executed tools, execution time (in ms), and sanitization traces.

---

## 📂 Project Structure

```
├── agent/                  # Core Agent Planning Layer
│   ├── memory.py           # Short-term session memory for context
│   ├── planner.py          # Deterministic sequential tool planner
│   ├── response_generator.py # Rule-based fallback text responses
│   ├── run_agent.py        # Entry point wrapper and coordinator
│   └── tool_selector.py    # Intent routing and entity parsing
├── database/               # E-Commerce datasets (JSON and SQLite)
│   ├── init_sqlite.py      # Database sync / seed utility
│   ├── orders.json         # Raw order mock database
│   └── products.json       # Raw product catalog mock database
├── logs/                   # Developer execution logs
│   └── agent.log           # JSON Lines execution logs
├── models/                 # Typed contracts (Pydantic models)
├── repositories/           # Repository Pattern data adapters
├── services/               # Integrations (Generative AI client & Logger)
├── tools/                  # Single-purpose query tools
├── ui/                     # Premium custom Streamlit layouts & styles
├── tests/                  # Automated pytest testing suite
├── .env.example            # Environment variables template
├── app.py                  # Streamlit entry point script
└── requirements.txt        # Package dependencies list
```

---

## 🚀 Quick Start (Local Setup)

### 1. Clone & Set Up Virtual Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure Credentials (Optional)
Copy `.env.example` to `.env` and fill in your API key to enable natural conversational responses:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Initialize Database & Run
```powershell
python database\init_sqlite.py
python -m streamlit run app.py
```

*By default, the server runs on http://localhost:8501.*

---

## 🎯 Sample Prompts to Try

*   **Order Tracking**: `"Where is ORD-1004?"`
*   **Product Lookup**: `"Show PRD-4001 details"`
*   **Contextual Comparison**: Ask `"Where is ORD-1004?"` followed by `"Find cheaper alternatives"`. The agent remembers that you are looking at Sony headphones and displays lower-priced alternatives (JBL and boAt) side-by-side.
*   **Keyword Search**: `"Find running shoes"`

---

## 🧪 Testing

The repository includes a comprehensive testing suite verifying wrapper execution, intent routing, context memory, and data integrity:

```powershell
python -m pytest
```
