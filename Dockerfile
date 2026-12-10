FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080
WORKDIR /app

COPY requirements.txt .
RUN apt-get update \
    && apt-get install -y --no-install-recommends --only-upgrade \
        libc-bin libc6 libssl3t64 libzstd1 openssl openssl-provider-legacy \
    && rm -rf /var/lib/apt/lists/* \
    && python -m pip install --no-cache-dir --upgrade pip==26.3.1 \
    && python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip uninstall --yes pip \
    && rm -rf /usr/local/lib/python3.12/ensurepip \
    && groupadd --system projecttrack \
    && useradd --system --gid projecttrack projecttrack

COPY app.py models.py ./
COPY static/ static/
COPY templates/ templates/

USER projecttrack
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
    CMD ["python", "-c", "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:' + os.environ['PORT'] + '/healthz', timeout=3).close()"]
CMD ["sh", "-c", ": \"${DATABASE_URL:?Set DATABASE_URL for persistent storage}\"; exec gunicorn --no-control-socket --bind \"0.0.0.0:${PORT}\" --access-logfile - --error-logfile - app:app"]
