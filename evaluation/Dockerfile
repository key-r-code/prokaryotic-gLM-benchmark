# Prokaryotic gLM Benchmark - Evaluation Container
# This Dockerfile will be built out to include Prodigal, BLAST+, HMMER,
# and other bioinformatics tools required for the evaluation pipeline.

FROM python:3.11-slim

WORKDIR /app

# System dependencies (to be expanded)
# RUN apt-get update && apt-get install -y \
#     prodigal \
#     ncbi-blast+ \
#     hmmer \
#     && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENTRYPOINT ["python", "cli.py"]
