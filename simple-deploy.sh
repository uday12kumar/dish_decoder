#!/bin/bash
set -e

# Load environment from .env
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

RESOURCE_GROUP="dish-decoder-rg"
WEBAPP_NAME="dish-decoder"
REGISTRY_NAME="dishdecoder"
IMAGE_NAME="dish_decoder-web"

echo "=== Step 1: Getting ACR credentials ==="
ACR_PASSWORD=$(az acr credential show --name ${REGISTRY_NAME} --query "passwords[0].value" --output tsv)
echo "Got ACR password"

echo "=== Step 2: Setting container configuration ==="
az webapp config container set \
  --resource-group $RESOURCE_GROUP \
  --name $WEBAPP_NAME \
  --container-image-name "${REGISTRY_NAME}.azurecr.io/${IMAGE_NAME}:latest" \
  --container-registry-url "https://${REGISTRY_NAME}.azurecr.io" \
  --container-registry-user "${REGISTRY_NAME}" \
  --container-registry-password "$ACR_PASSWORD"

echo "=== Step 3: Setting app configuration ==="
az webapp config appsettings set \
  --resource-group $RESOURCE_GROUP \
  --name $WEBAPP_NAME \
  --settings \
  WEBSITES_PORT=8000 \
  POSTGRES_DB=$POSTGRES_DB \
  POSTGRES_USER=$POSTGRES_USER \
  POSTGRES_PASSWORD=$POSTGRES_PASSWORD \
  POSTGRES_HOST="dish-decoder-db.postgres.database.azure.com" \
  POSTGRES_PORT=5432 \
  DJANGO_SECRET_KEY="$DJANGO_SECRET_KEY" \
  DJANGO_ALLOWED_HOSTS="$WEBAPP_NAME.azurewebsites.net,localhost" \
  DJANGO_SUPERUSER_USERNAME="$DJANGO_SUPERUSER_USERNAME" \
  DJANGO_SUPERUSER_EMAIL="$DJANGO_SUPERUSER_EMAIL" \
  DJANGO_SUPERUSER_PASSWORD="$DJANGO_SUPERUSER_PASSWORD" \
  OPENAI_API_KEY="$OPENAI_API_KEY" \
  DEBUG=False

echo "=== Step 4: Restarting web app ==="
az webapp restart --resource-group $RESOURCE_GROUP --name $WEBAPP_NAME

echo "=== Deployment Complete ==="
echo "App URL: https://$WEBAPP_NAME.azurewebsites.net"
echo "Logs: az webapp log tail --name $WEBAPP_NAME --resource-group $RESOURCE_GROUP"
