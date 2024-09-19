#!/bin/bash

cp docker/Dockerfile .

# Variables
IMAGE_NAME="streamlit_app_image"  # Change to your desired image name
CONTAINER_NAME="streamlit_app_container"  # Change to your desired container name
DOCKERFILE_PATH="."  # Assuming the Dockerfile is in the current directory
PORT_MAPPING="8501:8501"  # Mapping Streamlit's default port

# Stop and remove any existing container with the same name
docker stop $CONTAINER_NAME
docker rm $CONTAINER_NAME

# Rebuild the image (without cache)
docker build --no-cache -t $IMAGE_NAME $DOCKERFILE_PATH

# Run the container with the rebuilt image
docker run -d --name $CONTAINER_NAME -p $PORT_MAPPING $IMAGE_NAME


rm Dockerfile