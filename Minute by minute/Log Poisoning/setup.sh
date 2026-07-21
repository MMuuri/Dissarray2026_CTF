#!/bin/bash
# ==============================================
# CTF Challenge Setup Script
# "Cron Log Injection"
# ==============================================

set -e

IMAGE_NAME="cron-log-injection"
CONTAINER_NAME="cron-log-ctf"
PORT=6080

echo "================================================"
echo "   CTF Challenge: Cron Log Injection"
echo "================================================"
echo ""

if ! command -v docker &>/dev/null; then
    echo "[ERROR] Docker is not installed."
    exit 1
fi

echo "[+] Docker found."

if docker ps -a --format '{{.Names}}' | grep -q "^${CONTAINER_NAME}$"; then
    echo "[+] Removing existing container..."
    docker stop $CONTAINER_NAME 2>/dev/null || true
    docker rm $CONTAINER_NAME 2>/dev/null || true
fi

echo "[+] Building Docker image..."
docker build -t $IMAGE_NAME .

echo "[+] Starting challenge container..."
docker run -d \
    --name $CONTAINER_NAME \
    -p $PORT:6080 \
    --security-opt seccomp=unconfined \
    --tmpfs /tmp:exec,mode=1777 \
    $IMAGE_NAME

echo ""
echo "================================================"
echo "   Challenge is LIVE!"
echo "================================================"
echo ""
echo "   URL:          http://localhost:$PORT/"
echo "   VNC Password: ctf2026"
echo "   CTF User:     ctfuser"
echo "   CTF Password: ctfpassword"
echo ""
echo "   Flag location: /root/flag.txt (root only)"
echo "   Log file:      /var/log/app/app.log (writable)"
echo "   Parser script: /opt/parser.sh (runs every minute)"
echo ""
echo "================================================"
echo ""
echo "Useful commands:"
echo "   View logs:    docker logs $CONTAINER_NAME"
echo "   Stop:         docker stop $CONTAINER_NAME"
echo "   Remove:       docker rm $CONTAINER_NAME"
echo "   Root shell:   docker exec -it $CONTAINER_NAME bash"
echo ""