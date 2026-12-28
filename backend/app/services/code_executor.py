
import subprocess
import tempfile
import time
from pathlib import Path

DOCKER_IMAGE = "python:3.12-slim"

MAX_OUTPUT_BYTES = 64 * 1024
STARTUP_TIMEOUT = 30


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
            temp_path = Path(temp_dir)

            code_file = temp_path / "main.py"
            stdout_file = temp_path / "stdout.txt"
            stderr_file = temp_path / "stderr.txt"
            cid_file = temp_path / "container.id"

            code_file.write_text(source_code, encoding="utf-8")

            command = [
                "docker", "run",
                "-i",
                "--rm",
                "--cidfile", str(cid_file),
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

            start_time = time.monotonic()
            execution_start = None

            timed_out = False
            output_exceeded = False

            with open(stdout_file, "wb") as out, \
                 open(stderr_file, "wb") as err:

                process = subprocess.Popen(
                    command,
                    stdin=subprocess.PIPE,
                    stdout=out,
                    stderr=err
                )

                try:
                    if input_data:
                        process.stdin.write(input_data.encode("utf-8"))

                    process.stdin.close()

                    while process.poll() is None:
                        now = time.monotonic()

                        if cid_file.exists() and execution_start is None:
                            execution_start = now

                        if execution_start is None:
                            if now - start_time > STARTUP_TIMEOUT:
                                timed_out = True
                                break
                        elif now - execution_start > timeout_seconds:
                            timed_out = True
                            break

                        if (
                            stdout_file.stat().st_size > MAX_OUTPUT_BYTES
                            or stderr_file.stat().st_size > MAX_OUTPUT_BYTES
                        ):
                            output_exceeded = True
                            break

                        time.sleep(0.05)

                finally:
                    if process.poll() is None:
                        if cid_file.exists():
                            container_id = cid_file.read_text().strip()

                            if container_id:
                                subprocess.run(
                                    ["docker", "kill", container_id],
                                    capture_output=True,
                                    timeout=5,
                                    check=False
                                )

                        try:
                            process.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            process.kill()
                            process.wait()

            stdout = stdout_file.read_bytes()[:MAX_OUTPUT_BYTES]
            stderr = stderr_file.read_bytes()[:MAX_OUTPUT_BYTES]

            if timed_out:
                return {
                    "success": False,
                    "stdout": stdout.decode("utf-8", errors="replace"),
                    "stderr": "Code execution timed out",
                    "exit_code": None,
                    "timed_out": True
                }

            if output_exceeded:
                return {
                    "success": False,
                    "stdout": stdout.decode("utf-8", errors="replace"),
                    "stderr": "Output limit exceeded (64 KB)",
                    "exit_code": None,
                    "timed_out": False
                }

            return {
                "success": process.returncode == 0,
                "stdout": stdout.decode("utf-8", errors="replace"),
                "stderr": stderr.decode("utf-8", errors="replace"),
                "exit_code": process.returncode,
                "timed_out": False
            }

    except Exception as error:
        return {
            "success": False,
            "stdout": "",
            "stderr": str(error),
            "exit_code": None,
            "timed_out": False
        }

