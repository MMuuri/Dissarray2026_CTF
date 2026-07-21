FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV VNC_PASSWORD=ctf2026

# Install dependencies
RUN apt-get update && apt-get install -y \
    cron \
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
RUN echo "DISA{cr0n_l0g_1nj3ct10n}" > /root/flag.txt \
    && chmod 600 /root/flag.txt \
    && chown root:root /root/flag.txt

# ---- LOG DIRECTORY SETUP ----
# App log directory - ctfuser can write here
RUN mkdir -p /var/log/app \
    && touch /var/log/app/app.log \
    && touch /var/log/app/parser.log \
    && chmod 777 /var/log/app \
    && chmod 666 /var/log/app/app.log \
    && chmod 644 /var/log/app/parser.log

# ---- PARSER SCRIPT ----
COPY files/parser.sh /opt/parser.sh
RUN chmod 755 /opt/parser.sh \
    && chown root:root /opt/parser.sh

# ---- HINT FILES ----
RUN mkdir -p /home/ctfuser/Desktop
COPY files/README.txt /home/ctfuser/Desktop/README.txt
RUN chown -R ctfuser:ctfuser /home/ctfuser/Desktop

# ---- POPULATE FAKE LOG ENTRIES (red herrings) ----
RUN echo 'INFO: Application started successfully' >> /var/log/app/app.log && \
    echo 'INFO: Database connection established' >> /var/log/app/app.log && \
    echo 'WARN: High memory usage detected' >> /var/log/app/app.log && \
    echo 'CMD:/bin/echo healthcheck' >> /var/log/app/app.log && \
    echo 'INFO: User login: admin' >> /var/log/app/app.log && \
    echo 'ERROR: Failed to write to /tmp/cache' >> /var/log/app/app.log && \
    echo 'CMD:/usr/bin/uptime' >> /var/log/app/app.log && \
    echo 'INFO: Scheduled backup completed' >> /var/log/app/app.log

# ---- VNC SETUP ----
RUN mkdir -p /home/ctfuser/.vnc \
    && echo "$VNC_PASSWORD" | vncpasswd -f > /home/ctfuser/.vnc/passwd \
    && chmod 600 /home/ctfuser/.vnc/passwd \
    && chown -R ctfuser:ctfuser /home/ctfuser/.vnc

RUN printf '#!/bin/bash\nexec startxfce4\n' > /home/ctfuser/.vnc/xstartup \
    && chmod +x /home/ctfuser/.vnc/xstartup \
    && chown ctfuser:ctfuser /home/ctfuser/.vnc/xstartup

# ---- ENTRYPOINT ----
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 6080
CMD ["/entrypoint.sh"]