from __future__ import annotations

import json
import os
import warnings
from typing import Any

# Suppress warnings from legacy generative AI library versions
warnings.filterwarnings("ignore", category=FutureWarning)


class LLMService:
    def __init__(self) -> None:
        # Load environment variables automatically from root .env
        try:
            from dotenv import load_dotenv
            load_dotenv()
        except Exception:
            pass

        self.gemini_key = os.getenv("GEMINI_API_KEY")
        self.openai_key = os.getenv("OPENAI_API_KEY")

        # Auto-detect provider based on available keys
        if self.gemini_key:
            self.provider = "gemini"
        elif self.openai_key:
            self.provider = "openai"
        else:
            self.provider = "rules"

        # Recommended latest model specs instead of hardcoded legacy names
        self.gemini_model = "gemini-2.5-flash"
        self.openai_model = "gpt-4o-mini"

    @property
    def enabled(self) -> bool:
        return self.provider in {"gemini", "openai"}

    def generate_response(
        self,
        intent_name: str,
        user_message: str,
        tool_results: dict[str, Any],
        memory_context: str
    ) -> dict[str, Any] | None:
        if not self.enabled:
            return None

        prompt = f"""
You are a helpful, polite, and professional e-commerce AI shopping assistant.
Generate a conversational response to the user's message based ONLY on the provided tool execution results and memory context.

Rules:
1. NEVER fabricate or hallucinate any information. If a field or product is not in the tool results, state clearly that you cannot find it.
2. Be natural, customer-friendly, and concise.
3. Generate 2 to 4 contextual suggested follow-up questions that the user might want to click next.
4. Return ONLY a valid JSON object matching the schema below. No other text or markdown.

Memory Context:
{memory_context}

User Message:
"{user_message}"

Tool Execution Results:
{json.dumps(tool_results, indent=2)}

Schema:
{{
  "message": "Conversational assistant response text",
  "suggestions": ["suggested follow-up question 1", "suggested follow-up question 2", ...]
}}
"""

        try:
            raw_response = self._call_llm(prompt, is_json=True)
            return json.loads(raw_response)
        except Exception:
            return None

    def _call_llm(self, prompt: str, is_json: bool = False) -> str:
        if self.provider == "gemini":
            import google.generativeai as genai
            genai.configure(api_key=self.gemini_key)
            model = genai.GenerativeModel(self.gemini_model)
            generation_config = {
                "response_mime_type": "application/json"
            } if is_json else None
            response = model.generate_content(prompt, generation_config=generation_config)
            return response.text.strip()

        elif self.provider == "openai":
            import openai
            client = openai.OpenAI(api_key=self.openai_key)
            response_format = {"type": "json_object"} if is_json else None
            response = client.chat.completions.create(
                model=self.openai_model,
                messages=[{"role": "user", "content": prompt}],
                response_format=response_format
            )
            return response.choices[0].message.content.strip()

        raise ValueError(f"Unsupported provider: {self.provider}")
