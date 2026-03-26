from __future__ import annotations

from pathlib import Path
import json
import os
import time
import urllib.error
import urllib.request

FRAMEWORK_ROOT = Path(__file__).parent.parent.parent
BASE_URL = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com").rstrip("/")
API_URL = f"{BASE_URL}/v1/messages"
API_KEY = os.environ.get("ANTHROPIC_AUTH_TOKEN") or os.environ.get("ANTHROPIC_API_KEY", "")
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")


class ModelAccessError(RuntimeError):
    pass


def api_available() -> bool:
    return bool(API_KEY)


def read_path(relative_path: str) -> str:
    path = FRAMEWORK_ROOT / relative_path
    return path.read_text(encoding="utf-8")


def call_model(user_message: str, system: str = "", max_tokens: int = 700, retries: int = 2) -> str:
    payload = {
        "model": MODEL,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": user_message}],
    }
    if system:
        payload["system"] = system
    for attempt in range(retries + 1):
        try:
            request = urllib.request.Request(
                API_URL,
                data=json.dumps(payload).encode(),
                headers={
                    "Content-Type": "application/json",
                    "x-api-key": API_KEY,
                    "anthropic-version": "2023-06-01",
                },
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.loads(response.read())
            return data["content"][0]["text"]
        except urllib.error.HTTPError as exc:
            body = exc.read().decode()
            if exc.code in (401, 403):
                raise ModelAccessError(f"API {exc.code}: {body[:200]}") from exc
            if attempt < retries and exc.code in (429, 529):
                time.sleep(5 * (attempt + 1))
                continue
            raise RuntimeError(f"API {exc.code}: {body[:200]}") from exc
        except Exception:
            if attempt < retries:
                time.sleep(3)
                continue
            raise


def judge(response: str, criterion: str) -> tuple[bool, str]:
    prompt = f"""你是严格的测试评估器。判断【模型响应】是否满足【验证标准】。

【验证标准】
{criterion}

【模型响应】
{response}

仅输出 JSON：{{"passed": true或false, "reason": "一句话原因"}}"""
    result = call_model(prompt, max_tokens=180)
    clean = result.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
    try:
        data = json.loads(clean)
        return bool(data["passed"]), str(data.get("reason", ""))
    except Exception:
        lowered = result.lower()
        if '"passed": true' in lowered or '"passed":true' in lowered:
            return True, result
        return False, f"无法解析 judge 输出: {result[:120]}"
