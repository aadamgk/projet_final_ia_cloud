APP_NAME="ynov-adam-projetfinal"
REGISTRY="registry.hub.docker.com"
DOCKER_IMAGE="pseudo-docker-git/mlflow-server"

# Build de l'image Docker
docker build -t $DOCKER_IMAGE .

# Push sur Docker Hub
docker push $DOCKER_IMAGE

# Connexion à Azure
az login

# Déploiement sur Azure Web App
az webapp config container set \
    --name $APP_NAME \
    --resource-group VOTRE_RESOURCE_GROUP \
    --docker-custom-image-name $DOCKER_IMAGE \
    --docker-registry-server-url https://index.docker.io

# Redémarrage de l'app
az webapp restart --name $APP_NAME --resource-group VOTRE_RESOURCE_GROUP
