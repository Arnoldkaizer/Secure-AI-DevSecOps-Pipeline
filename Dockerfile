FROM python:3.14-slim

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd --system appuser \
    && useradd --system --gid appuser --create-home appuser

RUN python -m pip install --no-cache-dir --upgrade pip==26.3

RUN find / -xdev -type f -perm /6000 -exec chmod a-s {} +

WORKDIR /app

COPY --chown=appuser:appuser app/main.py .

USER appuser

CMD ["python", "main.py"]