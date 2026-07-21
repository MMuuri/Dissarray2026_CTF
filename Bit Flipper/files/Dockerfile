FROM python:3.11-slim

WORKDIR /app

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

RUN mkdir -p /root && \
    echo "DISA{cbc_b1t_flip_master}" > /root/flag.txt && \
    chmod 600 /root/flag.txt

EXPOSE 5000

CMD ["python3", "app.py"]
