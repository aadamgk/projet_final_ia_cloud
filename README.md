# Projet Final IA Cloud - California Housing Price Predictor 🏡

**Développé par : Adam & Hafsa**

## Description

Application de prédiction du prix médian de maisons en Californie, basée sur le dataset California Housing (1990). L'utilisateur renseigne les caractéristiques d'un bien immobilier et obtient une estimation en USD, accompagnée d'une explication générée par un LLM (Ollama sur AWS).

---

## Architecture

```
[Streamlit - GCP Cloud Run]
        ↓
[Serveur MCP FastMCP - Heroku]
        ↓
[MLflow Azure - Random Forest Model]
        ↓
[Azure Blob Storage - Artefacts]
        +
[Ollama AWS - Explication LLM]
```

---

## Services déployés

| Service | Cloud | URL |
|---------|-------|-----|
| **Front Streamlit** | Google Cloud Run | https://streamlit-housing-827123125388.europe-west1.run.app/ |
| **Back MCP FastAPI** | Heroku | https://mcp-housing-4c6b71fda0e2.herokuapp.com/sse |
| **MLflow Tracking** | Azure Web App | https://mlflow-adam-projetfinal-dycghkd4c7afdecc.francecentral-01.azurewebsites.net |
| **Artifact Store** | Azure Blob Storage | mlaboratoryprojetfinal |
| **LLM Ollama** | AWS EC2 | http://13.60.233.78:8080 |

---

## Stack technique

- **Front :** Streamlit, FastMCP Client
- **Back :** FastMCP Server, MLflow, scikit-learn, numpy
- **MLOps :** MLflow Tracking + Azure Blob Storage
- **Modèle :** Random Forest Regressor (100 estimateurs, max_depth=6)
- **LLM :** Ollama sur AWS EC2

---

## Structure du projet

```
projet_final_ia_cloud/
├── front/
│   ├── app.py              # Application Streamlit
│   ├── Dockerfile
│   ├── push.sh             # Déploiement GCP Cloud Run
│   └── requirements.txt
├── back/
│   ├── serveur.py          # Serveur MCP FastMCP
│   ├── Dockerfile
│   ├── push.sh             # Déploiement Heroku
│   └── requirements.txt
└── mlflow_server/
    ├── train.py            # Script d'entraînement Random Forest
    ├── Dockerfile
    └── push.sh             # Déploiement Azure Web App
```

---

## MLOps - MLflow

Le serveur MLflow est hébergé sur Azure Web App et utilise Azure Blob Storage pour stocker les artefacts. Le script `train.py` entraîne un modèle Random Forest sur le dataset California Housing et log les paramètres, métriques et le modèle dans MLflow.

- **Expérience :** `Projet_Final`
- **Modèle enregistré :** `housing-rf-model`
- **Métriques trackées :** MSE, n_estimators, max_depth
