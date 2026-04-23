"""
    Microatividade 4 — Leitura de arquivo em Python
        O que a atividade pede

        Você deve criar um script chamado ler.txt.py que:
            leia um arquivo externo no formato .txt
            armazene o conteúdo em uma variável
            imprima todo o conteúdo do arquivo
            imprima apenas a primeira linha
            imprima apenas os 3 primeiros caracteres
            utilize também a estrutura with open para leitura
            exiba novamente o conteúdo utilizando o with
"""
import os

def verifica_arquivo():
    """Verifica se o arquivo de teste existe, caso contrário, cria um"""
    print("\n","-" * 50)
    if not os.path.exists("loremipsum.txt"):
        print("\nArquivo 'loremipsum.txt' não encontrado. Criando um arquivo de teste...")
        with open("loremipsum.txt", "w") as f:
            f.write("""Lorem ipsum dolor sit amet, consectetur adipiscing elit,
    sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.
    Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi
    ut aliquip ex ea commodo consequat. Duis aute irure dolor in
    reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.
    Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia
    deserunt mollit anim id est laborum.""")
    else:
        print("\nArquivo 'loremipsum.txt' encontrado. Prosseguindo com a leitura...\n")


verifica_arquivo() 

# Abrindo o arquivo
arquivo = open("loremipsum.txt", "r")

# Lendo todo o conteúdo
conteudo = arquivo.read()
print("-" * 50)
print(f"\n**Conteúdo completo:\n\n\t{ conteudo }\n\n")


# Abrindo novamente para ler linha a linha

arquivo.seek(0) # Voltar para o início do arquivo
print("-" * 50)
print(f"\n**Primeira linha:\n\n\t{ arquivo.readline() }\n")


# Lendo novamente para pegar os primeiros caracteres
print("-" * 50)
print(f"\n**Primeiros 3 caracteres:\n\n\t{ conteudo[:3] }\n")

# Fechando o arquivo
arquivo.close()

# Forma correta usando WITH
print("-" * 50)
print("\n**Leitura usando WITH:\n\n\t")

with open("loremipsum.txt", "r") as f:
    conteudo = f.read()
    print(f"\t{ conteudo }\n")
