"""Invoca SQL não confiável apenas dentro de container Docker descartável."""

import json
import subprocess
from pathlib import Path

IMAGE = "lab-semantica-sql:phase2"


def run_sql(sql: str, dataset_dir: Path, docker_exe: str = "docker") -> dict[str, object]:
    if not isinstance(sql, str) or len(sql) > 16000:
        raise ValueError("SQL must be a string of at most 16000 characters")
    database = (dataset_dir / "dataset.duckdb").resolve(strict=True)
    if not database.is_file():
        raise ValueError("Dataset path must be a file")
    mount = f"type=bind,src={database},dst=/data/dataset.duckdb,readonly"
    command = [
        docker_exe,
        "run",
        "--rm",
        "--pull",
        "never",
        "--network",
        "none",
        "--read-only",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--pids-limit",
        "64",
        "--memory",
        "256m",
        "--cpus",
        "1",
        "--ulimit",
        "nofile=64:64",
        "--ulimit",
        "fsize=1048576:1048576",
        "--user",
        "65534:65534",
        "--tmpfs",
        "/tmp:rw,noexec,nosuid,size=16m",
        "--mount",
        mount,
        "-i",
        IMAGE,
    ]
    completed = subprocess.run(
        command,
        input=json.dumps({"sql": sql}),
        text=True,
        capture_output=True,
        timeout=15,
        check=False,
    )
    if len(completed.stdout) > 1_000_000 or len(completed.stderr) > 16_000:
        raise ValueError("Container output limit exceeded")
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or f"Container exit {completed.returncode}")
    return json.loads(completed.stdout)
