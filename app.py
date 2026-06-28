from __future__ import annotations

import sys
import importlib
from dotenv import load_dotenv
load_dotenv()

import streamlit as st

# Reload all local project modules to ensure fresh code is loaded on rerun/refresh
for module_name in list(sys.modules.keys()):
    if module_name.startswith(("ui", "agent", "tools", "repositories", "services", "models", "utils", "config")):
        try:
            importlib.reload(sys.modules[module_name])
        except Exception:
            pass

from ui.styles import get_css
from agent.memory import ConversationMemory
from agent.run_agent import SupportAgent
from config import APP_NAME, SHOW_REASONING_DEFAULT
from repositories.factory import get_repository
from ui.chat import render_header, render_landing, render_message, render_response


st.set_page_config(page_title=APP_NAME, page_icon="AI", layout="centered")
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False
st.markdown(get_css(st.session_state.dark_mode), unsafe_allow_html=True)


def bootstrap() -> None:
    if "memory" not in st.session_state:
        st.session_state.memory = ConversationMemory()
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "show_reasoning" not in st.session_state:
        st.session_state.show_reasoning = SHOW_REASONING_DEFAULT
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = False


def clear_conversation() -> None:
    st.session_state.memory = ConversationMemory()
    st.session_state.chat_history = []


def handle_prompt(user_query: str) -> None:
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    repository = get_repository()
    agent = SupportAgent(
        repository=repository,
        memory=st.session_state.memory
    )
    with st.spinner("AI is thinking..."):
        response = agent.handle(user_query)
    st.session_state.chat_history.append({"role": "assistant", "response": response})


bootstrap()
render_header()

with st.popover("Menu"):
    st.toggle("Dark Mode", key="dark_mode")
    st.toggle("Show Agent Reasoning", key="show_reasoning")
    st.toggle("Show System Logs", key="show_system_logs")
    st.button("Clear Conversation", on_click=clear_conversation, use_container_width=True)
    if st.session_state.chat_history:
        export_text = ""
        for item in st.session_state.chat_history:
            role = "Customer" if item["role"] == "user" else "Assistant"
            content = item["content"] if item["role"] == "user" else item["response"].message
            export_text += f"{role}: {content}\n\n"
        st.download_button(
            label="Export Chat",
            data=export_text,
            file_name="chat_history.txt",
            mime="text/plain",
            use_container_width=True,
        )
    try:
        from config import LOG_DIR
        log_file = LOG_DIR / "agent.log"
        if log_file.exists():
            with open(log_file, "r", encoding="utf-8") as f:
                logs_data = f.read()
            st.download_button(
                label="Download Execution Logs",
                data=logs_data,
                file_name="agent_execution.log",
                mime="text/plain",
                use_container_width=True,
            )
    except Exception:
        pass
    st.caption("E-commerce AI Support Agent MVP")

if not st.session_state.chat_history:
    render_landing(handle_prompt)

for idx, item in enumerate(st.session_state.chat_history):
    if item["role"] == "user":
        render_message("user", item["content"])
    else:
        render_response(item["response"], idx, handle_prompt, st.session_state.show_reasoning)

prompt = st.chat_input("Type your message...")
if prompt:
    handle_prompt(prompt)
    st.rerun()

if st.session_state.get("show_system_logs"):
    st.markdown("---")
    st.subheader("System Execution Logs")
    try:
        from config import LOG_DIR
        log_file = LOG_DIR / "agent.log"
        if log_file.exists():
            with open(log_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
            latest_lines = [line.strip() for line in lines[-8:] if line.strip()][::-1]
            for line in latest_lines:
                st.code(line, language="json")
        else:
            st.info("No logs generated yet. Submit a message to write logs.")
    except Exception as e:
        st.error(f"Failed to read logs: {e}")

