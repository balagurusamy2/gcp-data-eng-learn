FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ .

USER nobody
CMD ["functions-framework", "--target=__TARGET__", "--source=main.py", "--signature-type=__SIGNATURE__", "--port=8080"]
