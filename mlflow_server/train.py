import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import mlflow
import mlflow.sklearn
import os

mlflow.set_tracking_uri("https://mlflow-adam-projetfinal-dycghkd4c7afdecc.francecentral-01.azurewebsites.net")
experience = mlflow.set_experiment("Projet_Final")

os.environ["AZURE_STORAGE_CONNECTION_STRING"] = os.getenv("AZURE_STORAGE_CONNECTION_STRING", "")  

data = fetch_california_housing()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

with mlflow.start_run(experiment_id=experience.experiment_id, run_name="RandomForestRegressor"):
    n_estimators = 100
    max_depth = 6
    
    rf = RandomForestRegressor(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
    rf.fit(X_train, y_train)
    
    predictions = rf.predict(X_test)
    mse = mean_squared_error(y_test, predictions)
    
    mlflow.log_param("n_estimators", n_estimators)
    mlflow.log_param("max_depth", max_depth)
    mlflow.log_metric("mse", mse)
    
    mlflow.sklearn.log_model(rf, "model")
    
    print(f"Modèle entraîné avec MSE: {mse}")
    print("Envoi vers Azure terminé.")