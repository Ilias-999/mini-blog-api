# Use the official CPython 3.12 image on Debian slim (small, secure-ish base)
FROM python:3.12-slim

# All subsequent paths are relative to /app inside the container
WORKDIR /app

# Don't write .pyc files; send logs straight to stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Copy requirements first to leverage Docker layer caching
COPY requirements.txt .

# Install Python dependencies (no wheel cache -> smaller image)
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the rest of your source code
COPY . .

# Document that the process inside listens on 8000 (purely informal for Docker)
EXPOSE 8000

# Start Gunicorn (a WSGI server) and bind on all interfaces, port 8000.
# "wsgi:app" means: import `app` from wsgi.py (i.e., `app = create_app()` in that file)
CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
