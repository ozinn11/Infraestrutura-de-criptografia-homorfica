import tenseal as ts
import boto3
import os

def carregar_contexto_privado():
    with open("contexto_privado.bin", "rb") as f:
        return ts.context_from(f.read())

def enviar_para_s3(nome_arquivo, s3_client, bucket_name):
    print(f"[CLIENTE] Enviando {nome_arquivo} para o Bucket S3...")
    s3_client.upload_file(nome_arquivo, bucket_name, nome_arquivo)

def executar_fluxo_criptografia():
    # Conexão parametrizada para o container local do LocalStack S3
    s3 = boto3.client(
        's3',
        endpoint_url='http://localhost:4566',
        aws_access_key_id='test',
        aws_secret_access_key='test',
        region_name='us-east-1'
    )
    bucket = "exames-criptografados"
    
    contexto = carregar_contexto_privado()
    
    # Dicionário de dados idêntico ao utilizado nas evidências do seu relatório
    dados_saude = {
        "norte.bin": [40, 50],
        "sul.bin": [30, 60, 45],
        "leste.bin": [35, 42, 28]
    }
    
    # Criptografa e serializa cada região
    for arquivo_bin, valores in dados_saude.items():
        print(f"[CLIENTE] Criptografando dados para {arquivo_bin}: {valores}")
        # Transforma a lista de inteiros em um vetor criptografado homomórfico
        vetor_cifrado = ts.bfv_vector(contexto, valores)
        
        # Grava os bytes criptografados em disco
        with open(arquivo_bin, "wb") as f:
            f.write(vetor_cifrado.serialize())
            
        # Faz o upload para a nuvem simulada
        enviar_para_s3(arquivo_bin, s = s3, bucket_name = bucket)
        
    # Envia também o contexto público para que o servidor consiga fazer as contas
    enviar_para_s3("contexto_publico.bin", s3, bucket)
    print("[CLIENTE] Cargas de dados e chaves públicas enviadas com sucesso!")

if __name__ == "__main__":
    executar_fluxo_criptografia()