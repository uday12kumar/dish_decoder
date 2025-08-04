#!/bin/bash

# Load environment variables from .env file
if [ -f .env ]; then
    echo "Loading environment variables from .env file..."
    export $(cat .env | grep -v '^#' | xargs)
fi

# Set variables (with defaults if not in .env)
export REGISTRY_NAME=${REGISTRY_NAME:-dishdecoderacr}
export IMAGE_NAME=${IMAGE_NAME:-dish_decoder-web}
export IMAGE_TAG=${IMAGE_TAG:-latest}

ACR_LOGIN_SERVER=$(az acr show --name $REGISTRY_NAME --query loginServer --output tsv)

docker-compose -f docker-compose.prod.yml build

docker-compose -f docker-compose.prod.yml push

az acr repository show-tags --name $REGISTRY_NAME --repository $IMAGE_NAME --output table
