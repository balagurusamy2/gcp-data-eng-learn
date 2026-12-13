FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ .

USER nobody
CMD ["functions-framework", "--target=hello", "--source=main.py", "--signature-type=http", "--port=8080"]
