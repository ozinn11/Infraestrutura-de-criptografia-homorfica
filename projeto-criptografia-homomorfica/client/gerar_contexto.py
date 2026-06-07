import tenseal as ts

def inicializar_criptografia():
    print("[CLIENTE] Inicializando parâmetros criptográficos (Esquema BFV)...")
    
    # Configuração do contexto do TenSEAL para o esquema BFV
    contexto = ts.context(
        ts.SCHEME_TYPE.BFV,
        poly_modulus_degree=4096,
        plain_modulus=1032193
    )
    
    # Garante a geração automática do par de chaves (pública e privada)
    contexto.generate_galois_keys()
    
    # 1. Salva o contexto PRIVADO (Contém a chave secreta de descriptografia)
    # Este arquivo DEVE ficar exclusivamente na máquina do cliente
    with open("contexto_privado.bin", "wb") as f:
        f.write(contexto.serialize(save_secret_key=True))
    print("[CLIENTE] 'contexto_privado.bin' gerado com sucesso.")
    
    # 2. Transforma o contexto em PÚBLICO (Remove a chave privada da memória)
    contexto.make_context_public()
    
    # 3. Salva o contexto PÚBLICO (Será enviado para o servidor processar)
    with open("contexto_publico.bin", "wb") as f:
        f.write(contexto.serialize(save_secret_key=False))
    print("[CLIENTE] 'contexto_publico.bin' gerado com sucesso (sem chave secreta).")

if __name__ == "__main__":
    inicializar_criptografia()