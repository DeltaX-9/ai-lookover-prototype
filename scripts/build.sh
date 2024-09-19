#!/bin/bash

# Variables
IMAGE_NAME="streamlit_app_image"  # Your desired image name
CONTAINER_NAME="streamlit_app_container"  # Your desired container name
DOCKERFILE_PATH="./docker/Dockerfile"  # Correct path to Dockerfile relative to the 'script' folder
PORT_MAPPING="8501:8501"  # Mapping Streamlit's default port

# Stop and remove any existing container with the same name
docker stop $CONTAINER_NAME
docker rm $CONTAINER_NAME

# Rebuild the image (without cache)
docker build --no-cache -t $IMAGE_NAME -f $DOCKERFILE_PATH ..

# Run the container with the rebuilt image
docker run -d --name $CONTAINER_NAME -p $PORT_MAPPING $IMAGE_NAME
