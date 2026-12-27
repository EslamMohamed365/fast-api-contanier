FROM python:3.15.3-alpine3.25
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
EXPOSE 8080
WORKDIR /usr/src/app
COPY requirements.txt .
RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt
COPY --chown=1001:1001 main.py .
USER 1001:1001
CMD [ "fastapi","run","main.py","--host","0.0.0.0","--port","8080" ]
