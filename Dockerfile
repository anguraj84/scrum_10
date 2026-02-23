```
# Stage 1: Build stage
FROM python:3.11-slim AS builder

WORKDIR /app

COPY src/requirements.txt .

RUN pip install --user -r requirements.txt

# Stage 2: Production stage
FROM python:3.11-slim

WORKDIR /app

COPY --from=builder /root/.local /root/.local
COPY src/ .

ENV PATH=/root/.local/bin:$PATH

RUN pip install fastapi[all]==0.95.0

RUN useradd -m appuser
USER appuser

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
```