FROM python:3.12.15-slim

RUN python -m pip install --no-cache-dir duckdb==1.5.6
COPY worker.py /worker.py
USER 65534:65534
ENTRYPOINT ["python", "/worker.py"]
