import tenseal as ts
import boto3

def carregar_contexto_privado():
    with open("contexto_privado.bin", "rb") as f:
        return ts.context_from(f.read())

def descriptografar_resultados():
    s3 = boto3.client(
        's3',
        endpoint_url='http://localhost:4566',
        aws_access_key_id='test',
        aws_secret_access_key='test',
        region_name='us-east-1'
    )
    bucket = "exames-criptografados"
    contexto_privado = carregar_contexto_privado()
    
    regioes_meta = {
        "norte_resultado.bin": 2,  # Quantidade de exames originais enviados
        "sul_resultado.bin": 3,
        "leste_resultado.bin": 3
    }
    
    print("\n" + "="*50)
    print("   RESULTADOS ANALÍTICOS DE SAÚDE (TEXTO CLARO)   ")
    print("="*50)
    
    for arquivo_res, qtd in regioes_meta.items():
        # Baixa o resultado calculado "às cegas" pelo servidor
        s3.download_file(bucket, arquivo_res, arquivo_res)
        
        with open(arquivo_res, "rb") as f:
            vetor_resultado_cifrado = ts.bfv_vector_from(contexto_privado, f.read())
            
        # OPERAÇÃO CRÍTICA: Descriptografia usando a chave privada local do cliente
        vetor_claro = vetor_resultado_cifrado.decrypt()
        soma_final = vetor_claro[0] # Recupera o valor da soma contido no vetor
        
        # Calcula a média localmente
        media = soma_final / qtd
        
        regiao_nome = arquivo_res.split("_")[0].upper()
        print(f"Região: {regiao_nome:<5} | Soma: {soma_final:<3} | Qtd: {qtd} | Média: {media:.1f}")
        
    print("="*50)

if __name__ == "__main__":
    descriptografar_resultados()