FROM python:3.14-slim

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*


RUN python -m pip install --no-cache-dir --upgrade pip==26.3

WORKDIR /app

COPY app/main.py .

CMD ["python", "main.py"]