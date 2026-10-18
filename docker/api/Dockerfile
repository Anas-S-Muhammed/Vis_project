FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir fastapi uvicorn pydantic
ENV PYTHONPATH=/app/src
EXPOSE 8000
CMD ["uvicorn","hindsight.serve.app:app","--host","0.0.0.0","--port","8000"]
