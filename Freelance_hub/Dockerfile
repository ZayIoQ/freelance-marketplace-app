
FROM python:3.11-slim as builder


WORKDIR /app


COPY requirements.txt .


RUN pip install --no-cache-dir --prefix=/install -r requirements.txt



FROM python:3.11-slim


RUN groupadd -r appgroup && useradd -r -g appgroup appuser

WORKDIR /app


COPY --from=builder /install /usr/local


COPY . .


RUN chown -R appuser:appgroup /app


EXPOSE 8000


USER appuser


CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]