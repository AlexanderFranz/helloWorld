# HelloWorld AI Studio

Modernes Fullstack-AI-Starterprojekt auf Python-Basis mit FastAPI + einem eleganten Frontend. Ideal für schnelle Container-Deployments auf Azure Container Apps inkl. CI/CD Pipeline.

## Features
- ⚡ FastAPI Backend mit Chat-Endpunkt
- 🎨 Modernes Frontend (Tailwind, Glas-UI)
- 🧠 AI-Logik modular in `app/ai.py`
- 🐳 Docker-ready
- 🚀 GitHub Actions Pipeline für Azure Container Apps

## Lokaler Start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Öffne dann: http://localhost:8000

## Docker
```bash
docker build -t helloworld-ai .
docker run -p 8000:8000 helloworld-ai
```

## Azure Container Apps (Kurzsetup)
1. **Azure Ressourcen erstellen**
   - Resource Group
   - Azure Container Registry (ACR)
   - Azure Container App

2. **GitHub Secrets setzen**
   - `AZURE_CREDENTIALS` (Service Principal JSON)
   - `AZURE_CONTAINER_REGISTRY` (z. B. `myregistry.azurecr.io`)
   - `AZURE_ACR_USERNAME`
   - `AZURE_ACR_PASSWORD`
   - `AZURE_RESOURCE_GROUP`
   - `AZURE_CONTAINER_APP`

3. **Deploy Pipeline**
   - Push auf `main` triggert die Pipeline unter `.github/workflows/azure-container-apps.yml`.

## AI-Integration
Die aktuelle Antwortlogik ist bewusst simpel, damit du schnell starten kannst. In `app/ai.py` kannst du z. B. OpenAI oder Azure OpenAI integrieren.

## Struktur
```
app/
  main.py
  ai.py
  static/
    index.html
    styles.css
    app.js
.github/
  workflows/
    azure-container-apps.yml
Dockerfile
requirements.txt
```
