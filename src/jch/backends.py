"""Language model backends for ``LLMAgent``.

``OpenAICompatibleBackend`` talks to any server implementing the OpenAI chat
completions API (hosted APIs, vLLM, Ollama and similar), using only the Python
standard library. The API key is read from an environment variable so that it
never appears in configuration files or logs.

``ReplayBackend`` returns fixed answers and is used in tests.
"""

from __future__ import annotations

import json
import os
import urllib.request


class OpenAICompatibleBackend:
    def __init__(self, base_url: str, model: str, api_key_env: str = "JCH_API_KEY",
                 temperature: float = 0.0, max_tokens: int = 64, timeout: float = 60.0) -> None:
        self.url = base_url.rstrip("/") + "/chat/completions"
        self.model = model
        self.api_key_env = api_key_env
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout

    def complete(self, prompt: str) -> str:
        key = os.environ.get(self.api_key_env)
        if not key:
            raise RuntimeError(f"Set the environment variable {self.api_key_env} to use this backend.")
        body = json.dumps({"model": self.model, "temperature": self.temperature,
                           "max_tokens": self.max_tokens,
                           "messages": [{"role": "user", "content": prompt}]}).encode()
        request = urllib.request.Request(self.url, data=body, method="POST", headers={
            "Content-Type": "application/json", "Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            data = json.loads(response.read())
        return data["choices"][0]["message"]["content"]


class ReplayBackend:
    def __init__(self, answers):
        self.answers = list(answers)
        self.prompts: list[str] = []

    def complete(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return self.answers[(len(self.prompts) - 1) % len(self.answers)]
