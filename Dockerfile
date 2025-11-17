FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
ENV MODEL_DIR=/app/models
ENV LOG_DIR=/app/logs
CMD ["uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "80"]
