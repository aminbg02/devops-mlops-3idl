# Atelier DevOps & MLOps

[![CI](https://github.com/aminbg02/devops-mlops-3idl/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/aminbg02/devops-mlops-3idl/actions/workflows/ci.yml) [![CI-CD-CT](https://github.com/aminbg02/devops-mlops-3idl/actions/workflows/ct.yml/badge.svg?branch=main)](https://github.com/aminbg02/devops-mlops-3idl/actions/workflows/ct.yml)

Ce dépôt regroupe les deux travaux pratiques du module DevOps & MLOps (2026–2027).

**Binôme :** Ben Ghorbal Mohammed Amine ([@aminbg02](https://github.com/aminbg02)) et Bey Youssef ([@youssefbey](https://github.com/youssefbey))

## Contenu du dépôt

| TP | Dossier | Compte rendu associé | Workflow |
|---|---|---|---|
| **TP1 — DevOps** | [`tp-devops/`](tp-devops/) | [`Compte_rendu_TP1_DevOps.pdf`](Compte_rendu_TP1_DevOps.pdf) | [`ci.yml`](.github/workflows/ci.yml) |
| **TP2 — MLOps** | [`tp-mlops/`](tp-mlops/) | [`Compte_rendu_TP2_MLOps.pdf`](Compte_rendu_TP2_MLOps.pdf) | [`ct.yml`](.github/workflows/ct.yml) |

## Structure

```
.
├── .github/workflows/      ci.yml (TP1) et ct.yml (TP2)
├── tp-devops/              API FastAPI, tests, Dockerfile, Compose, manifests Kubernetes
├── tp-mlops/               pipeline DVC, MLflow, API de prédiction, dérive, porte de qualité
├── Compte_rendu_TP1_DevOps.pdf
├── Compte_rendu_TP2_MLOps.pdf
└── README.md
```

## Lancer le TP1

```powershell
cd tp-devops
py -3.11 -m venv .venv; .venv\Scripts\activate
pip install -r requirements.txt
pytest tests/ -v
docker compose up --build -d        # http://localhost:8000/docs ($env:API_PORT=8001 si le port est pris)

minikube start --driver=docker
minikube image load tp-api:1.0
kubectl apply -f k8s/deployment.yaml
```

## Lancer le TP2

```powershell
cd tp-mlops
py -3.11 -m venv .venv; .venv\Scripts\activate
pip install -r requirements.txt
$env:PYTHONUTF8=1
dvc repro                           # préparer, valider, entraîner (9 runs)
python src/enregistrer.py           # registre MLflow, alias @champion
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
pytest tests/ -v
docker build -f api/Dockerfile -t api-modele-ml:1.0 .
docker run -d --name api-vins -p 8000:8000 api-modele-ml:1.0
```
