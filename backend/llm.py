"""LLM provider interface (docs/lld.md §8.1) and the mode guard.

OpenAI by default (Responses API, structured outputs); Anthropic by config. Model from LLM_MODEL;
none is hard-coded. In Socratic mode the schema has only `questions`, so the model can't hand
back a creative answer; in Assisted mode it returns 2-3 options and the person picks.
"""
from __future__ import annotations

import json
from typing import Literal, Protocol, TypeVar

from pydantic import BaseModel, Field

from backend.config import Settings

T = TypeVar("T", bound=BaseModel)


class Refused(Exception):
    pass


class Option(BaseModel):
    title: str
    premise: str = Field(description="one sentence: emotion, not plot")
    story: str
    hook: str
    why_it_fits: str = ""


class AssistedOptions(BaseModel):
    options: list[Option] = Field(min_length=2, max_length=3)


class SocraticQuestions(BaseModel):
    model_config = {"extra": "forbid"}
    questions: list[str] = Field(min_length=1)


def mode_schema(mode: str) -> type[BaseModel]:
    return SocraticQuestions if mode == "socratic" else AssistedOptions


class Verdicts(BaseModel):
    class V(BaseModel):
        check_id: str
        passed: bool | None
        note: str
    verdicts: list[V]


class LLMProvider(Protocol):
    async def parse(self, system: str, content: list[dict], schema: type[T],
                    effort: Literal["low", "medium", "high"] = "medium") -> T: ...


class OpenAIProvider:
    def __init__(self, settings: Settings):
        from openai import AsyncOpenAI
        if not settings.openai_api_key or not settings.llm_model:
            raise Refused("OpenAI needs OPENAI_API_KEY and LLM_MODEL")
        self.client = AsyncOpenAI(api_key=settings.openai_api_key.get_secret_value())
        self.model = settings.llm_model

    async def parse(self, system, content, schema, effort="medium"):
        parts = [{"type": "input_text", "text": c["text"]} if c["type"] == "text"
                 else {"type": "input_image", "image_url": c["url"]} for c in content]
        r = await self.client.responses.parse(model=self.model, instructions=system,
                                              input=[{"role": "user", "content": parts}], text_format=schema)
        if r.output_parsed is None:
            raise Refused(getattr(r, "refusal", None) or "the model refused or returned nothing")
        return r.output_parsed


def anthropic_image_source(url: str) -> dict:
    if url.startswith("data:"):
        media_type, data = url.removeprefix("data:").split(";base64,", 1)
        return {"type": "base64", "media_type": media_type, "data": data}
    return {"type": "url", "url": url}


class AnthropicProvider:
    """Anthropic Messages API over httpx with a forced tool call for structured output."""
    def __init__(self, settings: Settings):
        if not settings.anthropic_api_key or not settings.llm_model:
            raise Refused("Anthropic needs ANTHROPIC_API_KEY and LLM_MODEL")
        self.key = settings.anthropic_api_key.get_secret_value()
        self.model = settings.llm_model

    async def parse(self, system, content, schema, effort="medium"):
        import httpx
        parts = [{"type": "text", "text": c["text"]} if c["type"] == "text"
                 else {"type": "image", "source": anthropic_image_source(c["url"])} for c in content]
        body = {"model": self.model, "max_tokens": 8000, "system": system,
                "messages": [{"role": "user", "content": parts}],
                "tools": [{"name": "answer", "description": "Return the answer.", "input_schema": schema.model_json_schema()}],
                "tool_choice": {"type": "tool", "name": "answer"}}
        async with httpx.AsyncClient(timeout=300) as c:
            r = await c.post("https://api.anthropic.com/v1/messages", json=body,
                             headers={"x-api-key": self.key, "anthropic-version": "2023-06-01"})
        r.raise_for_status()
        for block in r.json()["content"]:
            if block["type"] == "tool_use":
                return schema.model_validate(block["input"])
        raise Refused("no structured answer")


def provider(settings: Settings) -> LLMProvider:
    return AnthropicProvider(settings) if settings.llm_provider == "anthropic" else OpenAIProvider(settings)


async def parse_for_mode(llm: LLMProvider, system: str, content: list[dict], mode: str):
    """The mode guard: whatever the model returns must fit the mode's schema, or it is refused."""
    schema = mode_schema(mode)
    out = await llm.parse(system, content, schema)
    if not isinstance(out, schema):
        out = schema.model_validate(json.loads(out.model_dump_json()) if isinstance(out, BaseModel) else out)
    return out
