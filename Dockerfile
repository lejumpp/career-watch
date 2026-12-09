FROM python:3.12-slim
WORKDIR /app
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright DATA_DIR=/data PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN apt-get update && apt-get install -y --no-install-recommends libatomic1 \
 && pip install --no-cache-dir -r requirements.txt playwright \
 && playwright install --with-deps chromium \
 && useradd --create-home app && mkdir /data && chown app /data
COPY --chmod=644 career_watch.py config.yaml ./
USER app
VOLUME /data
CMD ["python", "career_watch.py", "--loop"]
