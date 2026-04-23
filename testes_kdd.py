"""
    Trabalho Prático — Colocando tudo em ordem e guardando
        O que a atividade pede

        Você deve criar um script chamado kdd.py que:
            leia um arquivo .txt linha por linha utilizando with
            separe cada linha em palavras utilizando split()
            armazene todas as palavras em uma lista
            ordene as palavras com Bubble Sort
            ordene as palavras com Selection Sort
            ordene as palavras com o método sort()
            calcule o tempo de execução de cada método
            imprima os resultados na tela
            escolha um método de ordenação
            gere um novo arquivo .txt com as palavras ordenadas
"""

import os
import time


def bubble_sort(lista):
    array = lista.copy()
    n = len(array)

    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

    return array


def selection_sort(lista):
    array = lista.copy()

    for i in range(len(array)):
        menor_indice = i

        for j in range(i + 1, len(array)):
            if array[j] < array[menor_indice]:
                menor_indice = j

        array[i], array[menor_indice] = array[menor_indice], array[i]

    return array


def sort_nativo(lista):
    array = lista.copy()
    array.sort()
    return array


def ler_palavras_arquivo(nome_arquivo):
    palavras = list()

    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavras_linha = linha.split()
            palavras.extend(palavras_linha)

    return palavras


def medir_tempo_ordenacao(funcao, lista):
    inicio = time.time()
    resultado = funcao(lista)
    fim = time.time()

    tempo_execucao = fim - inicio
    return resultado, tempo_execucao


def salvar_palavras_ordenadas(nome_arquivo, palavras):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for palavra in palavras:
            arquivo.write(palavra + "\n")


arquivo_entrada = "entrada.txt"
arquivo_saida = "palavras_ordenadas.txt"

# Se o arquivo de entrada não existir, cria um exemplo
if not os.path.exists(arquivo_entrada):
    with open(arquivo_entrada, "w", encoding="utf-8") as arquivo:
        arquivo.write(
            "Este é um arquivo de exemplo para o trabalho prático.\n"
            "O objetivo é ler palavras, ordenar e salvar o resultado.\n"
            "Python permite manipular arquivos e comparar algoritmos de ordenação.\n"
        )

print(f"Arquivo de entrada: {arquivo_entrada}")

# Lendo palavras do arquivo
palavras = ler_palavras_arquivo(arquivo_entrada)

print("\nQuantidade de palavras lidas:", len(palavras))
print("Palavras originais:")
print(palavras)

# Bubble Sort
resultado_bubble, tempo_bubble = medir_tempo_ordenacao(bubble_sort, palavras)

# Selection Sort
resultado_selection, tempo_selection = medir_tempo_ordenacao(selection_sort, palavras)

# Sort nativo
resultado_sort, tempo_sort = medir_tempo_ordenacao(sort_nativo, palavras)

print("\nResultado Bubble Sort:")
print(resultado_bubble)
print(f"Tempo Bubble Sort: {tempo_bubble:.8f} segundos")

print("\nResultado Selection Sort:")
print(resultado_selection)
print(f"Tempo Selection Sort: {tempo_selection:.8f} segundos")

print("\nResultado sort() nativo:")
print(resultado_sort)
print(f"Tempo sort() nativo: {tempo_sort:.8f} segundos")

# Escolha do método final
palavras_ordenadas = resultado_sort

# Salvando no arquivo de saída
salvar_palavras_ordenadas(arquivo_saida, palavras_ordenadas)

print(f"\nArquivo de saída gerado com sucesso: {arquivo_saida}")