from __future__ import annotations

from langfuse.openai import OpenAI

from app.config import AppConfig


def _response_text(content: object) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content.strip()
    if not isinstance(content, list):
        raise ValueError("Format de contenu LLM inattendu.")

    parts: list[str] = []
    for block in content:
        if not isinstance(block, dict):
            raise ValueError("Format de bloc LLM inattendu.")
        if block.get("type") != "text":
            continue
        text = block.get("text")
        if not isinstance(text, str):
            raise ValueError("Bloc de texte LLM invalide.")
        parts.append(text)
    if not parts:
        raise ValueError("La reponse LLM ne contient aucun bloc de texte.")
    return "".join(parts).strip()


class OpenAICompatibleLLM:
    def __init__(self, config: AppConfig) -> None:
        self._client = OpenAI(api_key=config.llm_api_key, base_url=config.llm_api_base)
        self._model = config.llm_model
        self._temperature = config.llm_temperature
        self._max_tokens = config.llm_max_tokens

    def chat(self, messages: list[dict[str, str]]) -> str:
        response = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
            temperature=self._temperature,
            max_tokens=self._max_tokens,
        )
        return _response_text(response.choices[0].message.content)
