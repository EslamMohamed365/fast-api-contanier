FROM python:3.15-alpine3.25
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY --from=ghcr.io/astral-sh/uv:0.14 /uv /bin/
EXPOSE 8080
WORKDIR /usr/src/app
COPY pyproject.toml uv.lock ./
RUN uv sync --no-build --frozen --no-dev
COPY --chown=1001:1001 main.py .
USER 1001:1001
CMD [".venv/bin/uvicorn","main:app","--host","0.0.0.0","--port","8080" ]
