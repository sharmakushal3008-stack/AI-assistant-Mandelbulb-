# Technical Architecture & Tech Stack

# AI-Powered E-commerce Customer Support Agent

Version: 1.0

---

# 1. Technology Stack

## Frontend

| Technology | Purpose |
|------------|---------|
| Streamlit | Chat interface |
| HTML/CSS | Custom UI styling |
| Streamlit Components | Product cards, timelines, comparison views |
| Session State | Conversation memory |

---

## Backend

| Technology | Purpose |
|------------|---------|
| Python 3.12+ | Core language |
| FastAPI | API layer (optional but production-ready) |
| Pydantic | Data validation |
| Uvicorn | ASGI Server |

---

## AI Layer

| Technology | Purpose |
|------------|---------|
| Gemini 2.5 Flash / OpenAI GPT-4.1 | Intent detection & response generation |
| Prompt Engineering | Tool selection |
| LangGraph (Optional) | Agent orchestration |
| LangChain (Optional) | Tool abstraction |

> MVP will work without LangChain/LangGraph. The architecture is designed so they can be added later.

---

## Data Layer

### Current

- JSON Files
- SQLite Database

### Future

- PostgreSQL
- MongoDB
- MySQL
- E-commerce APIs

---

## Logging

- Python Logging
- Log Files
- Execution Timer

---

## Testing

- Pytest
- unittest

---

# 2. High-Level Architecture

```

                    User

                      │

                      ▼

          Streamlit Chat Interface

                      │

                      ▼

            Response Renderer

                      │

                      ▼

              Agent Controller

                      │

          Intent Detection (LLM)

                      │

                      ▼

             Tool Planner

                      │

         ┌────────────┼────────────┐

         ▼            ▼            ▼

   get_order()   get_product()   search_products()

         │            │            │

         └────────────┼────────────┘

                      ▼

             Repository Layer

          ┌───────────┴────────────┐

          ▼                        ▼

     JSON Repository        SQLite Repository

                      │

                      ▼

               Product & Order Data

```

---

# 3. Project Structure

```

ecommerce-ai-agent/

│

├── app.py                      # Streamlit Entry Point

├── config.py                   # Global configuration

├── requirements.txt

├── README.md

│

├── agent/

│   ├── run_agent.py

│   ├── planner.py

│   ├── memory.py

│   ├── prompts.py

│   ├── response_generator.py

│   └── tool_selector.py

│

├── tools/

│   ├── order_tool.py

│   ├── product_tool.py

│   ├── search_tool.py

│   └── base_tool.py

│

├── repositories/

│   ├── repository.py

│   ├── json_repository.py

│   ├── sqlite_repository.py

│   └── factory.py

│

├── database/

│   ├── products.db

│   ├── orders.db

│   ├── products.json

│   └── orders.json

│

├── models/

│   ├── order.py

│   ├── product.py

│   ├── response.py

│   └── message.py

│

├── ui/

│   ├── chat.py

│   ├── cards.py

│   ├── comparison.py

│   ├── timeline.py

│   └── styles.py

│

├── services/

│   ├── llm_service.py

│   ├── logger.py

│   └── session.py

│

├── utils/

│   ├── formatter.py

│   ├── constants.py

│   └── helpers.py

│

├── logs/

│

└── tests/

```

---

# 4. Layer Responsibilities

## UI Layer

Responsible for:

- Chat interface
- Rendering responses
- Product cards
- Comparison tables
- Order timeline
- Suggested prompts

No business logic should exist here.

---

## Agent Layer

Responsible for:

- Understanding user intent
- Planning actions
- Calling tools
- Maintaining conversation memory
- Returning structured responses

This is the brain of the application.

---

## Tool Layer

Each tool performs one responsibility only.

Example

```

get_order()

↓

Retrieve Order

↓

Return Order Object

```

Tools never generate responses.

---

## Repository Layer

Responsible for communicating with data sources.

The Agent should never directly access JSON or SQLite.

Instead

```

Agent

↓

Repository Interface

↓

JSON Repository

or

SQLite Repository

```

Switching databases should require changing only one configuration value.

---

## Response Layer

Converts structured data into UI-friendly objects.

Instead of returning plain text

```

"Price is 4999"

```

Return

```python
{
    "type": "product",
    "title": "...",
    "product": {...}
}
```

The frontend decides how to display it.

---

# 5. Repository Pattern

```

                 Repository

                      ▲

      ┌───────────────┴───────────────┐

      ▼                               ▼

JSONRepository               SQLiteRepository

```

Methods

```
get_order()

get_product()

search_products()
```

Both implementations expose identical methods.

---

# 6. Agent Workflow

```

User Question

↓

LLM Intent Detection

↓

Tool Planning

↓

Execute Tool

↓

Need another tool?

↓

Yes

↓

Execute Next Tool

↓

Generate Structured Response

↓

Render UI

```

---

# 7. Tool Execution Flow

Example

User

```
Suggest a cheaper alternative for my shoes.
```

Flow

```

Intent

↓

Get Order

↓

Extract Product ID

↓

Get Product

↓

Search Similar Products

↓

Compare Prices

↓

Generate Response

↓

Display Comparison Cards

```

---

# 8. Data Models

## Product

```python
Product

id

name

category

brand

price

rating

stock

description

image_url
```

---

## Order

```python
Order

order_id

product_id

quantity

status

tracking_number

expected_delivery

customer_name

shipping_address
```

---

## Response

```python
Response

type

title

message

data

suggestions

timestamp
```

---

# 9. Logging

Each request generates logs.

Example

```
User Question

↓

Intent

↓

Tool Selected

↓

Execution Time

↓

Result

↓

Response

↓

Completed
```

Log Levels

- INFO
- WARNING
- ERROR

---

# 10. Configuration

Example

```python
DATABASE = "sqlite"

LLM_PROVIDER = "gemini"

LOGGING = True

SHOW_REASONING = False
```

Changing configuration should require no code changes.

---

# 11. API Design (Optional)

```
POST /chat

POST /agent

GET /products/{id}

GET /orders/{id}

GET /health
```

---

# 12. Performance Goals

Average Response

< 2 sec

Database Query

< 100 ms

Tool Execution

< 200 ms

UI Render

< 300 ms

---

# 13. Security Considerations

- Input validation
- SQL injection protection
- Read-only repository access
- Environment variables for API keys
- Error sanitization
- Logging without sensitive data

---

# 14. Scalability Roadmap

Current

```
JSON

↓

SQLite

↓

Production
```

Future

```
SQLite

↓

PostgreSQL

↓

Redis Cache

↓

Cloud Storage

↓

Microservices

↓

Multi-Agent System
```

---

# 15. Future Integrations

- Shopify API
- WooCommerce API
- Amazon Seller API
- Stripe
- Razorpay
- WhatsApp Support
- Email Support
- Voice Assistant
- RAG Product Knowledge Base
- Recommendation Engine

---

# 16. Development Principles

- Modular architecture
- Single Responsibility Principle
- Clean separation of concerns
- Repository pattern
- Configuration-driven design
- Easy extensibility
- Production-ready folder structure
- Database independence