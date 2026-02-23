APP_NAME="ynov-adam-projetfinal"

# Connexion au service container d'Heroku
heroku container:login

# Build de l'image Docker
docker build -t $APP_NAME .

# Tag de l'image vers le registre Heroku
docker tag $APP_NAME registry.heroku.com/$APP_NAME/web

# Push de l'image
docker push registry.heroku.com/$APP_NAME/web

# Configuration du container
heroku stack:set container -a $APP_NAME

# Activation du container
heroku container:release web -a $APP_NAME

# Ouvrir l'application
heroku open -a $APP_NAME