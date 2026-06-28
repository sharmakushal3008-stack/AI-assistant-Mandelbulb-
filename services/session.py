from __future__ import annotations

from agent.memory import ConversationMemory


def get_memory() -> ConversationMemory:
    return ConversationMemory()

