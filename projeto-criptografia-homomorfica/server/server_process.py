import tenseal as ts
import boto3

def processar_dados_na_nuvem():
    # Dentro do Docker, se o script rodar acoplado, pode apontar para o host 'localstack'
    # Para rodar direto no terminal do Kali, mantemos localhost
    s3 = boto3.client(
        's3',
        endpoint_url='http://localhost:4566',
        aws_access_key_id='test',
        aws_secret_access_key='test',
        region_name='us-east-1'
    )
    bucket = "exames-criptografados"
    
    print("[SERVIDOR] Baixando parâmetros públicos do S3...")
    s3.download_file(bucket, "contexto_publico.bin", "contexto_publico.bin")
    
    with open("contexto_publico.bin", "rb") as f:
        contexto_publico = ts.context_from(f.read())
        
    arquivos_regioes = ["norte.bin", "sul.bin", "leste.bin"]
    
    for arquivo in arquivos_regioes:
        print(f"[SERVIDOR] Processando arquivo criptografado: {arquivo}")
        s3.download_file(bucket, arquivo, arquivo)
        
        with open(arquivo, "rb") as f:
            # Reconstrói o vetor cifrado usando apenas o contexto público
            vetor_criptografado = ts.bfv_vector_from(contexto_publico, f.read())
            
        # ==========================================================
        # MÁGICA DA CRIPTOGRAFIA HOMOMÓRFICA
        # Soma todos os elementos de dentro do vetor criptografado.
        # O servidor realiza a soma aritmética SEM SABER o que tem dentro!
        # ==========================================================
        soma_criptografada = vetor_criptografado.sum()
        
        # Serializa o resultado (que continua 100% criptografado)
        nome_resultado = f"{arquivo.split('.')[0]}_resultado.bin"
        with open(nome_resultado, "wb") as f:
            f.write(soma_criptografada.serialize())
            
        # Envia o resultado criptografado de volta para o S3
        print(f"[SERVIDOR] Enviando resultado calculado para o S3: {nome_resultado}")
        s3.upload_file(nome_resultado, bucket, nome_resultado)
        
    print("[SERVIDOR] Todo o processamento homomórfico em lote foi finalizado com sucesso!")

if __name__ == "__main__":
    processar_dados_na_nuvem()