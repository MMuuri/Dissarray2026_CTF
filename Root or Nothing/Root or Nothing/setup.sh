#!/bin/bash
# ==============================================
# CTF Challenge Setup Script
# "SUID Abuse" - noVNC Challenge
# ==============================================

set -e

IMAGE_NAME="ctf-suid-challenge"
CONTAINER_NAME="ctf-suid"
PORT=6080

echo "================================================"
echo "   CTF Challenge: SUID Abuse - Setup Script"
echo "================================================"
echo ""

# ---- Check Docker is installed ----
if ! command -v docker &>/dev/null; then
    echo "[ERROR] Docker is not installed. Please install Docker first."
    echo "        https://docs.docker.com/get-docker/"
    exit 1
fi

echo "[+] Docker found."

# ---- Stop and remove existing container if running ----
if docker ps -a --format '{{.Names}}' | grep -q "^${CONTAINER_NAME}$"; then
    echo "[+] Removing existing container..."
    docker stop $CONTAINER_NAME 2>/dev/null || true
    docker rm $CONTAINER_NAME 2>/dev/null || true
fi

# ---- Build the image ----
echo "[+] Building Docker image (this may take a few minutes)..."
docker build -t $IMAGE_NAME .

echo "[+] Image built successfully."

# ---- Run the container ----
echo "[+] Starting challenge container..."
docker run -d \
    --name $CONTAINER_NAME \
    -p $PORT:6080 \
    --security-opt seccomp=unconfined \
    $IMAGE_NAME

