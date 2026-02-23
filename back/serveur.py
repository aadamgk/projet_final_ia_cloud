import json
import mlflow
import os
import numpy as np
from fastmcp import FastMCP

# Création du serveur MCP
mcp = FastMCP("housing-predictor")

# Configuration MLFlow
os.environ["AZURE_STORAGE_CONNECTION_STRING"] = os.getenv("AZURE_STORAGE_CONNECTION_STRING", "")

MLFLOW_TRACKING_URI = os.getenv(
    "MLFLOW_TRACKING_URI",
    "https://mlflow-adam-projetfinal-dycghkd4c7afdecc.francecentral-01.azurewebsites.net"
)


# Chargement du modèle au démarrage
model = None

def get_model():
    global model
    if model is None:
        mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
        model = mlflow.sklearn.load_model("models:/housing-rf-model/1")
    return model


@mcp.tool()
def predict_price(
    MedInc: float,
    HouseAge: float,
    AveRooms: float,
    AveBedrms: float,
    Population: float,
    AveOccup: float,
    Latitude: float,
    Longitude: float
) -> str:
    """Prédit le prix médian d'une maison en Californie à partir de ses caractéristiques."""
    
    features = np.array([[MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude]])
    
    model = get_model()
    prediction = model.predict(features)[0]
    
    result = {
        "predicted_price": round(prediction * 100000, 2),
        "unit": "USD",
        "features_received": {
            "MedInc": MedInc,
            "HouseAge": HouseAge,
            "AveRooms": AveRooms,
            "AveBedrms": AveBedrms,
            "Population": Population,
            "AveOccup": AveOccup,
            "Latitude": Latitude,
            "Longitude": Longitude
        }
    }
    
    return json.dumps(result)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    mcp.run(transport="sse", host="0.0.0.0", port=port)