#!/bin/bash

PROJECT_ID="PROJECT_ID"
REGION="europe-west1"
IMAGE_NAME="streamlit-front"
APP_NAME="streamlit-front"

# Authentification Docker pour Google
gcloud auth configure-docker $REGION-docker.pkg.dev

# Build de l'image
docker build -t $IMAGE_NAME .

# Tag de l'image vers Artifact Registry
docker tag $IMAGE_NAME $REGION-docker.pkg.dev/$PROJECT_ID/$IMAGE_NAME/$IMAGE_NAME:latest

# Push de l'image
docker push $REGION-docker.pkg.dev/$PROJECT_ID/$IMAGE_NAME/$IMAGE_NAME:latest

# Déploiement sur Cloud Run
gcloud run deploy $APP_NAME \
    --image $REGION-docker.pkg.dev/$PROJECT_ID/$IMAGE_NAME/$IMAGE_NAME:latest \
    --platform managed \
    --region $REGION \
    --allow-unauthenticated \
    --port 8501