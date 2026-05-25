FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt
FROM python:3.11-slim
WORKDIR /app
RUN useradd -m botuser
USER botuser
COPY --from=builder /root/.local /home/botuser/.local
COPY --chown=botuser:botuser . .
ENV PATH=/home/botuser/.local/bin:$PATH
CMD ["python", "main.py"]