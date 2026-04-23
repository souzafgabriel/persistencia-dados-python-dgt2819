"""
    Microatividade 5 — Escrita de arquivo em Python
        O que a atividade pede

        Você deve criar um script chamado escrever.txt.py que:
            crie um arquivo de texto que ainda não existe
            crie uma lista de strings
            adicione frases nessa lista utilizando append
            escreva o conteúdo da lista no arquivo
            salve o arquivo gerado
            verifique se o conteúdo foi gravado corretamente
"""

# Criando lista de textos
texto = list()

texto.append("Primeira linha do arquivo")
texto.append("Segunda linha do arquivo")
texto.append("Terceira linha do arquivo")
texto.append("Quarta linha do arquivo")



# Abrindo arquivo para escrita (cria se não existir)
with open("texto.txt", "w") as arquivo:
    for linha in texto:
        arquivo.write(linha + "\n")

print("Arquivo texto.txt criado com sucesso!")