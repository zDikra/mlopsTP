FROM python:3.11-slim

WORKDIR /app

RUN useradd --create-home app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=app:app api/ ./api/
COPY --chown=app:app models/ ./models/

USER app

EXPOSE 8000

CMD ["uvicorn", "api.main_securisee:app", "--host", "0.0.0.0", "--port", "8000"]
