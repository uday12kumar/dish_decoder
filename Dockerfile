FROM python:3.12-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY . /app/

# Make entrypoint script executable
RUN chmod +x /app/init_container.sh

# Install system dependencies and SSH
RUN apt-get update && \
    apt-get install -y libpq-dev netcat-openbsd && \
    rm -rf /var/lib/apt/lists/*

COPY pyproject.toml .

RUN python3 -m pip install --upgrade pip

RUN python3 -m pip install -e .

COPY . .

EXPOSE 8000

# The CMD is set as a fallback, and will be overridden by docker-compose.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
