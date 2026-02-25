FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml /app/pyproject.toml
COPY src /app/src
RUN pip install --no-cache-dir .
CMD ["python", "-m", "snack_etl.pipeline", "--run-id", "k8s-hourly", "--count", "100", "--seed", "7"]
