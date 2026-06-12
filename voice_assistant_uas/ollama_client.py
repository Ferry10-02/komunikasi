import os
import subprocess


class OllamaClient:
    def __init__(self, model="llama3.2:1b", exec_path=None, timeout=60, keepalive="5m"):
        self.model = model
        self.timeout = timeout
        self.keepalive = keepalive
        self.exec_path = exec_path or os.getenv("OLLAMA_PATH") or os.getenv("OLLAMA_EXECUTABLE")

        if not self.exec_path:
            self.exec_path = r"C:\Users\ferry\AppData\Local\Programs\Ollama\ollama.exe"

        if not os.path.isfile(self.exec_path):
            raise FileNotFoundError(
                f"Ollama executable not found at {self.exec_path}. "
                "Set OLLAMA_PATH or OLLAMA_EXECUTABLE environment variable if needed."
            )

    def ask(self, prompt: str) -> str:
        command = [
            self.exec_path,
            "run",
            self.model,
            "--keepalive",
            self.keepalive,
            "--hidethinking",
            prompt,
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=self.timeout,
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Ollama error: {result.stderr.strip() or result.stdout.strip()}"
            )

        return result.stdout.strip()
