# Image Python 3.12
FROM python:3.12-slim

# Dossier de travail
WORKDIR /app

# Installer les dependances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code et le modele
COPY api/ ./api/
COPY models/ ./models/

# Port de l'API
EXPOSE 8000

# Demarrer FastAPI
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
