#!/bin/bash
set -e

echo "[+] Starting VNC server..."
su - ctfuser -c "vncserver :1 -geometry 1280x720 -depth 24 -localhost no"

echo "[+] Starting noVNC websocket proxy..."
websockify --web /usr/share/novnc/ 6080 localhost:5901 &

# Wait for websockify to start
sleep 2

# Create a redirect index.html so http://<ip>:6080/ auto-redirects to vnc.html
cat > /usr/share/novnc/index.html << 'HTML'
<!DOCTYPE html>
<html>
<head>
  <meta http-equiv="refresh" content="0; url=vnc.html">
  <script>window.location.href = "vnc.html";</script>
</head>
<body>
  <p>Redirecting to VNC interface... <a href="vnc.html">Click here</a> if not redirected.</p>
</body>
</html>
HTML

echo "[+] Challenge ready!"
echo "[+] Connect at: http://<your-server-ip>:6080/"
echo "[+] VNC Password: ctf2026"

# Keep container alive
tail -f /dev/null
