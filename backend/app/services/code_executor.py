
import subprocess
import tempfile
from pathlib import Path

DOCKER_IMAGE = "python:3.12-slim"


def execute_code(
    source_code: str,
    input_data: str = "",
    timeout_seconds: int = 5
):
    if not isinstance(source_code, str) or not source_code.strip():
        return {
            "success": False,
            "stdout": "",
            "stderr": "Code cannot be empty",
            "exit_code": None,
            "timed_out": False
        }

    timeout_seconds = max(1, min(timeout_seconds, 10))

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            code_file = Path(temp_dir) / "main.py"
            code_file.write_text(source_code, encoding="utf-8")

            command = [
                "docker", "run",
                "-i",
                "--rm",
                "--network=none",
                "--memory=128m",
                "--memory-swap=128m",
                "--cpus=0.5",
                "--pids-limit=64",
                "--read-only",
                "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m",
                "--cap-drop=ALL",
                "--security-opt=no-new-privileges:true",
                "--user=65534:65534",
                "--mount",
                f"type=bind,source={temp_dir},target=/code,readonly",
                "--workdir=/code",
                "--env=PYTHONDONTWRITEBYTECODE=1",
                DOCKER_IMAGE,
                "python", "/code/main.py"
            ]

            result = subprocess.run(
                command,
                input=input_data,
                capture_output=True,
                text=True,
                timeout=timeout_seconds + 30,
                check=False
            )

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "exit_code": result.returncode,
                "timed_out": False
            }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "stdout": "",
            "stderr": "Code execution timed out",
            "exit_code": None,
            "timed_out": True
        }

    except Exception as error:
        return {
            "success": False,
            "stdout": "",
            "stderr": str(error),
            "exit_code": None,
            "timed_out": False
        }
