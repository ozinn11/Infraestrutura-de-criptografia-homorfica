# HealthData Analytics S.A. — Criptografia Homomórfica (Sprint 4)

Este repositório contém a infraestrutura e o guia de execução para a Prova de Conceito (PoC) desenvolvida para a HealthData Analytics S.A. O objetivo é realizar o processamento analítico distribuído de dados médicos de forma 100% "cega" em ambiente de nuvem simulada, utilizando o esquema criptográfico BFV da biblioteca TenSEAL e o LocalStack S3.

A solução garante conformidade estrita com as diretrizes de segurança da LGPD, assegurando que os dados sensíveis permaneçam cifrados em repouso, em trânsito e durante o cálculo.

---

## 📁 Estrutura do Projeto

Garante que os teus ficheiros estão organizados exatamente desta forma na tua máquina (Kali Linux):

```text
projeto-criptografia-homomorfica/
├── docker-compose.yml           # Arquivo de infraestrutura do LocalStack
├── README.md                    # Manual de instruções principal
├── client/                      # Diretório do Cliente (Trusted Side)
│   ├── Dockerfile               # Isolamento de ambiente do cliente
│   ├── requirements.txt         # Dependências do Python no cliente
│   ├── gerar_contexto.py        # Geração de chaves homomórficas BFV
│   ├── client_encrypt_upload.py # Cifragem de dados e upload para o S3
│   └── client_decrypt.py        # Download do resultado, decodificação e médias
└── server/                      # Diretório do Servidor (Untrusted Side)
    ├── Dockerfile               # Isolamento de ambiente do servidor
    ├── requirements.txt         # Dependências do Python no servidor
    └── server_process.py        # Algoritmo de processamento homomórfico (.sum())
---

## 🛠️ Pré-requisitos

Antes de começar, certifica-te de que tens instalado:
* Docker e Docker Compose ativos.
* Python 3.10 ou superior.
* AWS CLI configurado na máquina.

---

## 🚀 Passo a Passo Operacional (Como Executar)

Siga rigorosamente a ordem dos comandos abaixo no seu terminal para rodar a esteira completa do projeto:

### Passo 1: Inicializar a Nuvem Simulada (LocalStack)
Na raiz do projeto (onde está o `docker-compose.yml`), sobe o container do serviço S3 em segundo plano:
$ docker compose up -d

*Dica: Executa "docker ps" para garantir que o container "localstack_s3_he" está online na porta 4566.*

### Passo 2: Criar o Bucket de Armazenamento Seguro
Cria o bucket corporativo dentro da nossa nuvem local simulada usando a AWS CLI:
$ aws --endpoint-url=http://localhost:4566 s3 mb s3://exames-criptografados

### Passo 3: Configurar o Ambiente e Gerar as Chaves (Cliente)
Entra na pasta do cliente, instala as dependências e gera os contextos criptográficos:
$ cd client
$ pip install -r requirements.txt
$ python gerar_contexto.py

*Nota: Isto criará o 'contexto_privado.bin' (que fica trancado no cliente) e o 'contexto_publico.bin'.*

### Passo 4: Criptografar os Dados e Enviar para o S3 (Cliente)
Executa o script que transforma os números dos exames em polinómios cifrados e faz o upload para a nuvem:
$ python client_encrypt_upload.py

### Passo 5: Processar as Somas Homomórficas (Servidor)
Muda para a pasta do servidor e executa o processamento em nuvem. O servidor vai somar os dados das regiões de forma 100% "cega", sem abrir a criptografia:
$ cd ../server
$ pip install -r requirements.txt
$ python server_process.py

### Passo 6: Descriptografar e Calcular as Médias (Cliente)
Volta à pasta do cliente para descarregar o resultado da soma feita pela nuvem, aplicar a tua chave privada e ver os resultados finais em texto claro:
$ cd ../client
$ python client_decrypt.py

---

## 📊 Validação de Saída Esperada

Se todos os passos forem executados corretamente, o Passo 6 imprimirá exatamente este output no teu terminal:

==================================================
   RESULTADOS ANALÍTICOS DE SAÚDE (TEXTO CLARO)   
==================================================
Região: NORTE | Soma: 90  | Qtd: 2 | Média: 45.0
Região: SUL   | Soma: 135 | Qtd: 3 | Média: 45.0
Região: LESTE | Soma: 105 | Qtd: 3 | Média: 35.0
==================================================

## 🔒 Auditoria de Segurança (LGPD)
* A chave privada NUNCA sai da pasta 'client/'.
* O Servidor não tem capacidade matemática de descriptografar os dados (opera apenas com o contexto público).
* Qualquer tentativa de roubo de dados no S3 resultará apenas em leitura de bytes ilegíveis (.bin).
