[README.md](https://github.com/user-attachments/files/24538357/README.md)
# Live News Sentiment App 📰🚀

A full-stack cloud-native application used to demonstrate the **DevOps lifecycle**. This project features a Python FastAPI backend and a React frontend, fully containerized with Docker and orchestrated with Kubernetes.

## 🏗 Architecture
- **Frontend**: React (Vite) - Serves the UI.
- **Backend**: FastAPI (Python) - Performs sentiment analysis on news headlines.
- **Infrastructure**: Docker, Docker Compose, Kubernetes.

## 🚀 Getting Started

### Prerequisites
- Docker Desktop

### Option 1: Run with Docker Compose (Quickest)
This will spin up both services locally.
```bash
docker compose up --build
```
Access the app at [http://localhost:8080](http://localhost:8080).

### Option 2: Run on Kubernetes (Production Simulation)
Deploy to a local cluster (like Minikube or Docker Desktop K8s).

1. **Build Images** (if using local K8s):
   ```bash
   docker build -t sentiment-backend:latest ./backend
   docker build -t sentiment-frontend:latest ./frontend
   ```
2. **Deploy**:
   ```bash
   kubectl apply -f k8s/
   ```
3. **Access**:
   - Frontend: `kubectl port-forward service/frontend-service 8080:80`
   - Backend: `kubectl port-forward service/backend-service 8000:8000`

## 📂 Folder Structure
```text
.
├── backend/            # FastAPI source code
├── frontend/           # React source code
├── k8s/                # Kubernetes Deployment & Service manifests
├── docker-compose.yaml # Local orchestration configuration
└── README.md
```

## 🛠 Tech Stack
- **Python 3.9**
- **Node.js 18**
- **Nginx** (Frontend serving)
- **TextBlob** (Sentiment Analysis)
