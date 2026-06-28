# 📐 Design Decisions Documentation

This document explains the technical architecture, design patterns, and engineering choices implemented in the **AI E-Commerce Shopping Assistant**.

---

## 1. Hybrid Agent Architecture: Deterministic Core + LLM Rephraser

A common challenge with customer-facing AI agents is hallucination—the agent fabricating order numbers, shipping details, or stock items. To solve this, this project implements a **Hybrid Pipeline**:

```mermaid
flowchart TD
    User["User Query"] --> Selector["Rule-Based Intent Selector"]
    Selector --> Planner["Deterministic Tool Planner"]
    Planner --> Tools["Query Tools"]
    Tools --> Repos["Data Repositories"]
    Repos --> RulesResp["Rules-Based Response (Serialized contract)"]
    
    subgraph LLM Rephrasing
        RulesResp --> CheckEnv{"LLM Active?"}
        CheckEnv -- Yes --> LLM["LLM (Gemini or OpenAI)"]
        LLM --> Conversational["Conversational Text Response"]
        CheckEnv -- No --> Conversational
    end
    
    Conversational --> UI["Rich UI Renderer"]
```

### 🧠 Intent & Tool Selection (Deterministic)
- **Design Choice**: The `ToolSelector` and `ToolPlanner` use a regex-based and keyword-driven classification router instead of prompting an LLM to select tools.
- **Rationale**: This guarantees that intent classification is 100% deterministic, immediate (0 ms overhead), and robust. The agent will never execute incorrect query paths or hallucinate ID numbers.

### 💬 Conversational Styling (LLM Post-Processing)
- **Design Choice**: The LLM (Gemini/OpenAI) is invoked **after** the tools run. It receives the raw database results and the user query, rephrasing the conversational text response naturally.
- **Rationale**: It yields a natural, friendly, and contextual response (e.g. mentioning customer names, status inflections) while guaranteeing that the underlying product schemas and prices are derived strictly from database records.

---

## 2. Zero-Configuration API Key Auto-Detection

- **Design Choice**: The `LLMService` automatically scans environment variables (populated via `.env`). If `GEMINI_API_KEY` is present, it binds to `gemini-2.5-flash`. If missing, it checks for `OPENAI_API_KEY` (`gpt-4o-mini`). If neither is configured, it falls back to local rules-based text response generation.
- **Rationale**: Simplifies onboarding. The application is completely functional out of the box with zero configuration (fallback mode), and automatically upgrades itself to full conversational AI the moment a user supplies credentials.

---

## 3. Dynamic Dark/Light Mode Theme System

- **Design Choice**: The stylesheet (`ui/styles.py`) defines UI components using semantic CSS custom properties (`var(--background)`, `var(--text)`, `var(--card)`, etc.).
- **Rationale**: Streamlit's default components and custom HTML injections often clash during theme shifts. By using CSS variable tokens mapped to a dynamic `get_css(dark_mode)` generator, the interface transitions between light and dark modes instantly with zero color styling conflicts or unreadable text blocks.

---

## 4. State & Context Retention (Short-Term Memory)

- **Design Choice**: The agent keeps track of the active product ID, order ID, and category in `ConversationMemory` across interactions.
- **Rationale**: Enables conversational follow-ups like *"Find cheaper alternatives"* or *"Is it available?"* without requiring the user to re-type product or order codes.

---

## 5. Security & Sanity Checks

- **Design Choice**: Product and order ID values are strictly parsed in the routing step. Any unknown query returns a structured error card with suggested templates.
- **Rationale**: Prevents prompt injection attempts and protects backend repositories from malicious database scan queries.
