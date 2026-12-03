FROM python:3.12.15-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704

RUN python -m pip install --no-cache-dir duckdb==1.5.6 sqlglot==30.36.0
COPY worker.py /worker.py
USER 65534:65534
ENTRYPOINT ["python", "/worker.py"]
