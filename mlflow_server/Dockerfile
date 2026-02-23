FROM python:3.13-slim

WORKDIR /app

RUN pip install --no-cache-dir mlflow azure-storage-blob azure-identity

EXPOSE 5000

CMD mlflow server \
    --host 0.0.0.0 \
    --port 5000 \
    --allowed-hosts '*' \
    --serve-artifacts \
    --backend-store-uri sqlite:///mlflow.db \
    --default-artifact-root wasbs://mlflow-artifacts@mlflowaboratoryprojetfinal.blob.core.windows.net/
