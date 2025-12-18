FROM python:3.12-slim

WORKDIR /app

COPY 1.py .
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "1.py"]


