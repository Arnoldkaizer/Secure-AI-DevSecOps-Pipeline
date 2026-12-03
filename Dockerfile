FROM python:3.14-slim

RUN python -m pip install --no-cache-dir --upgrade pip==26.3

WORKDIR /app

COPY app/main.py .

CMD ["python", "main.py"]