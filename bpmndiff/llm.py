"""Optional LLM adjudication for ambiguous element pairs.

Disabled by default so the prototype stays deterministic and offline.  Any
OpenAI-compatible chat-completions endpoint can be used:

    export BPMNDIFF_LLM=1
    export BPMNDIFF_LLM_URL=https://api.openai.com/v1/chat/completions
    export BPMNDIFF_LLM_MODEL=gpt-4o-mini
    export OPENAI_API_KEY=...

If the call fails, the questionable pairs remain flagged ``needs_review``.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import urllib.error
import urllib.request


class LLMRequestError(RuntimeError):
    """Raised when an LLM request cannot produce a JSON response."""


_DOTENV_KEYS = {
    "BPMNDIFF_LLM_API_KEY",
    "OPENAI_API_KEY",
    "BPMNDIFF_LLM_MODEL",
    "BPMNDIFF_LLM_URL",
}


def _read_dotenv() -> dict[str, str]:
    candidates = [
        Path.cwd() / ".env",
        Path(__file__).resolve().parent.parent / ".env",
    ]
    values: dict[str, str] = {}
    seen: set[Path] = set()
    for path in candidates:
        if path in seen or not path.is_file():
            continue
        seen.add(path)
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError as exc:
            raise LLMRequestError(f"cannot read dotenv file {path}") from exc
        for line_number, line in enumerate(lines, start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if stripped.startswith("export "):
                stripped = stripped[7:].lstrip()
            key, separator, raw_value = stripped.partition("=")
            key = key.strip()
            if not separator or key not in _DOTENV_KEYS:
                continue

            raw_value = raw_value.strip()
            if raw_value.startswith(("'", '"')):
                quote = raw_value[0]
                closing_quote = raw_value.find(quote, 1)
                if closing_quote < 0:
                    raise LLMRequestError(
                        f"invalid dotenv value at {path}:{line_number}"
                    )
                trailing = raw_value[closing_quote + 1 :].strip()
                if trailing and not trailing.startswith("#"):
                    raise LLMRequestError(
                        f"invalid dotenv value at {path}:{line_number}"
                    )
                value = raw_value[1:closing_quote]
            else:
                value = raw_value.split(" #", 1)[0].rstrip()
            values.setdefault(key, value)
    return values


class LLMAdjudicator:
    def __init__(
        self,
        url: str | None = None,
        model: str | None = None,
        api_key: str | None = None,
        timeout: float = 20.0,
    ) -> None:
        dotenv = _read_dotenv()
        self.url = (
            url
            or os.environ.get("BPMNDIFF_LLM_URL")
            or dotenv.get("BPMNDIFF_LLM_URL")
            or "https://api.openai.com/v1/chat/completions"
        )
        self.model = (
            model
            or os.environ.get("BPMNDIFF_LLM_MODEL")
            or dotenv.get("BPMNDIFF_LLM_MODEL")
            or "gpt-4o-mini"
        )
        self.api_key = (
            api_key
            or os.environ.get("BPMNDIFF_LLM_API_KEY")
            or os.environ.get("OPENAI_API_KEY")
            or dotenv.get("BPMNDIFF_LLM_API_KEY")
            or dotenv.get("OPENAI_API_KEY", "")
        )
        self.timeout = timeout

    @property
    def available(self) -> bool:
        return bool(self.api_key)

    def _prompt(self, pairs: list[tuple[str, str]]) -> str:
        lines = [
            "You compare labels of business-process elements from two model variants.",
            "For each numbered pair choose exactly one label:",
            "- identical: same meaning, only case/punctuation differs",
            "- synonym: same activity, different wording",
            "- meaning_changed: related wording but the business meaning differs",
            "- unmatched: unrelated elements",
            "Return a JSON array only, one object per pair:",
            '{"id": 0, "label": "synonym", "confidence": "high", "reason": "..."}',
            "Pairs:",
        ]
        for index, (left, right) in enumerate(pairs):
            lines.append(f'{index}. A="{left}" | B="{right}"')
        return "\n".join(lines)

    def complete_json(self, system_prompt: str, user_prompt: str) -> object:
        if not self.available:
            raise LLMRequestError(
                "LLM API key is missing; set BPMNDIFF_LLM_API_KEY or OPENAI_API_KEY"
            )
        payload = {
            "model": self.model,
            "temperature": 0,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        try:
            request = urllib.request.Request(
                self.url,
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.api_key}",
                },
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                response_body = response.read()
        except urllib.error.HTTPError as exc:
            detail = self._http_error_detail(exc)
            suffix = f": {detail}" if detail else ""
            raise LLMRequestError(
                f"LLM endpoint returned HTTP {exc.code}{suffix}"
            ) from exc
        except (urllib.error.URLError, OSError, TimeoutError, ValueError) as exc:
            raise LLMRequestError(
                "LLM request failed; check the endpoint URL and network"
            ) from exc

        try:
            body = json.loads(response_body.decode("utf-8"))
            content = body["choices"][0]["message"]["content"]
            if not isinstance(content, str):
                raise TypeError("response content is not text")
            content = content.strip()
            if content.startswith("```"):
                content = content.removeprefix("```").removesuffix("```").strip()
                if content.startswith("json"):
                    content = content[4:].strip()
            return json.loads(content)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise LLMRequestError(
                "LLM endpoint returned an invalid JSON response"
            ) from exc

    def _http_error_detail(self, error: urllib.error.HTTPError) -> str:
        try:
            response = json.loads(error.read().decode("utf-8"))
        except (OSError, UnicodeDecodeError, ValueError):
            return ""
        if not isinstance(response, dict):
            return ""
        detail = response.get("error")
        if isinstance(detail, dict):
            detail = detail.get("message") or detail.get("code")
        if not isinstance(detail, str):
            return ""
        if self.api_key:
            detail = detail.replace(self.api_key, "[redacted]")
        return " ".join(detail.split())[:300]

    def adjudicate(self, pairs: list[tuple[str, str]]) -> list[dict | None]:
        if not pairs:
            return []
        if not self.available:
            return [None] * len(pairs)
        try:
            parsed = self.complete_json(
                "You are a conservative BPMN process-model analyst. Answer with JSON only.",
                self._prompt(pairs),
            )
        except LLMRequestError:
            return [None] * len(pairs)

        results: list[dict | None] = [None] * len(pairs)
        if isinstance(parsed, dict):
            parsed = parsed.get("pairs", [])
        if isinstance(parsed, list):
            for item in parsed:
                if not isinstance(item, dict):
                    continue
                try:
                    index = int(item.get("id", -1))
                except (TypeError, ValueError):
                    continue
                if 0 <= index < len(pairs):
                    results[index] = item
        return results


def get_adjudicator(enabled: bool) -> LLMAdjudicator | None:
    if not enabled:
        return None
    adjudicator = LLMAdjudicator()
    return adjudicator if adjudicator.available else None
