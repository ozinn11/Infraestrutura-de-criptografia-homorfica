FROM python:3.10-slim

WORKDIR /app

# Instala as dependências necessárias para segurança e AWS
RUN pip install --no-cache-dir tenseal boto3

# Copia os scripts de criptografia do cliente
COPY gerar_contexto.py .
COPY client_encrypt_upload.py .
COPY client_decrypt.py .

CMD ["python", "gerar_contexto.py"]