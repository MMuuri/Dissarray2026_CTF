FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV USER=ctfuser
ENV VNC_PASSWORD=ctf2026
ENV RESOLUTION=1280x720

# Install dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    tigervnc-standalone-server \
    novnc \
    websockify \
    xfce4 \
    xfce4-terminal \
    xfce4-taskmanager \
    mousepad \
    sudo \
    findutils \
    curl \
    net-tools \
    procps \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Create low-privilege CTF user
RUN useradd -m -s /bin/bash ctfuser \
    && echo "ctfuser:ctfpassword" | chpasswd

# ---- FLAG SETUP ----
RUN echo "DISA{su1d_pYth0n}" > /root/flag.txt \
    && chmod 600 /root/flag.txt \
    && chown root:root /root/flag.txt

# ---- SUID PYTHON SETUP ----
# Copy python3 to a custom name and set SUID bit
RUN cp /usr/bin/python3 /usr/local/bin/python3 \
    && chown root:root /usr/local/bin/python3 \
    && chmod 4755 /usr/local/bin/python3

# ---- HINT FILES ----
RUN mkdir -p /home/ctfuser/Desktop

COPY files/README.txt /home/ctfuser/Desktop/README.txt


RUN chown -R ctfuser:ctfuser /home/ctfuser/Desktop

# ---- VNC SETUP ----
RUN mkdir -p /home/ctfuser/.vnc \
    && echo "$VNC_PASSWORD" | vncpasswd -f > /home/ctfuser/.vnc/passwd \
    && chmod 600 /home/ctfuser/.vnc/passwd \
    && chown -R ctfuser:ctfuser /home/ctfuser/.vnc

# xstartup for XFCE
RUN echo '#!/bin/bash\nexec startxfce4' > /home/ctfuser/.vnc/xstartup \
    && chmod +x /home/ctfuser/.vnc/xstartup \
    && chown ctfuser:ctfuser /home/ctfuser/.vnc/xstartup

# ---- noVNC REDIRECT ----
RUN echo '<!DOCTYPE html><html><head><meta http-equiv="refresh" content="0; url=vnc.html"><script>window.location.href="vnc.html";</script></head><body><a href="vnc.html">Click here</a></body></html>' > /usr/share/novnc/index.html

# ---- ENTRYPOINT ----
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 6080

CMD ["/entrypoint.sh"]