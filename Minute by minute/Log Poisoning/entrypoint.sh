#!/bin/bash
set -e

echo "[+] Setting up cron job..."
echo "* * * * * root /opt/parser.sh" > /etc/cron.d/log-parser
chmod 644 /etc/cron.d/log-parser

echo "[+] Starting cron..."
service cron start

echo "[+] Starting VNC server..."
su - ctfuser -c "vncserver :1 -geometry 1280x720 -depth 24 -localhost no"

echo "[+] Starting noVNC websocket proxy..."
websockify --web /usr/share/novnc/ 6080 localhost:5901 &

sleep 2

# Redirect index.html to vnc.html
cat > /usr/share/novnc/index.html << 'HTML'
<!DOCTYPE html>
<html>
<head>
  <meta http-equiv="refresh" content="0; url=vnc.html">
  <script>window.location.href = "vnc.html";</script>
</head>
<body>
  <p>Redirecting... <a href="vnc.html">Click here</a></p>
</body>
</html>
HTML

echo "[+] Challenge ready!"
echo "[+] Connect at: http://<your-server-ip>:6080/"
echo "[+] VNC Password: ctf2026"

tail -f /dev/null
