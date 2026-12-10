FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app/backend

# Install CPU-only PyTorch first
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch==2.13.0

# Install the remaining Python dependencies
COPY requirements-docker.txt ./requirements-docker.txt
RUN pip install -r requirements-docker.txt

# Copy application code and document storage
COPY app ./app
COPY documents /app/documents

# Create directories required at runtime
RUN mkdir -p /app/chroma_db /app/backend/generated_resumes

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
