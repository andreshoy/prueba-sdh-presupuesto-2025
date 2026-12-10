"""Hook de auditoria: separa lo que hace Andres (HUMANO) de lo que hace Claude (IA).

- UserPromptSubmit -> registra el prompt de Andres.
- PostToolUse      -> registra la accion de Claude (herramienta + objetivo), nunca
                      el contenido de archivos ni la salida de los comandos.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROJECT_DIR, log_event  # noqa: E402


def summarize(tool: str, args: dict) -> str:
    if tool == "Bash":
        return args.get("command", "")
    for key in ("file_path", "notebook_path", "path", "pattern", "url", "query", "description"):
        if args.get(key):
            return str(args[key]).replace(str(PROJECT_DIR) + "/", "")
    return ""


def main() -> None:
    payload = json.load(sys.stdin)
    event = payload.get("hook_event_name")
    if event == "UserPromptSubmit":
        log_event({"actor": "HUMANO", "event": "PROMPT", "prompt": payload.get("prompt", "")})
    elif event == "PostToolUse":
        tool = payload.get("tool_name", "")
        log_event({"actor": "IA", "event": "TOOL", "tool": tool,
                   "target": summarize(tool, payload.get("tool_input", {}) or {})})


if __name__ == "__main__":
    main()
