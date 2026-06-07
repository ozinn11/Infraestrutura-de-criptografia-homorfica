FROM python:3.10-slim

WORKDIR /app

# O servidor NÃO precisa do boto3 se você rodar o script consumindo direto,
# mas precisa do TenSEAL para efetuar os cálculos matemáticos na nuvem.
RUN pip install --no-cache-dir tenseal boto3

COPY server_process.py .

CMD ["python", "server_process.py"]