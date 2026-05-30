FROM python:3.11-slim

WORKDIR /app

# Install dependencies first (layer cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Don't run as root
RUN useradd -m botuser && chown -R botuser /app
USER botuser

# Health check (Render/Railway look for this)
HEALTHCHECK --interval=60s --timeout=10s --start-period=10s \
  CMD python -c "import requests; requests.get('https://api.telegram.org', timeout=5)"

CMD ["python", "main.py"]
