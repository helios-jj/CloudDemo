FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
RUN python -c "import sys; sys.path.insert(0,'app'); import classifier; classifier.train()"
ENV PORT=8080
EXPOSE 8080
CMD ["sh","-c","cd app && gunicorn -b 0.0.0.0:${PORT} -w 2 --timeout 180 main:app"]
