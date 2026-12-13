FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HERMES_HOME=/root/.hermes

RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl \
 && rm -rf /var/lib/apt/lists/*

RUN pip install "hermes-agent==0.19.0"

WORKDIR /app
RUN mkdir -p /root/.hermes
COPY config.yaml /root/.hermes/config.yaml
COPY app.py /app/app.py

EXPOSE 8080
CMD ["python", "/app/app.py"]
