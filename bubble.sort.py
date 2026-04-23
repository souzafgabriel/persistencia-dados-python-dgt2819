"""
    Microatividade 2 — Bubble Sort em Python
        O que a atividade pede

        Você deve criar um script chamado bubble.sort.py que:
            crie uma função chamada bubbleSort que recebe um array
            percorra o array com laços for
            compare os elementos lado a lado
            faça a troca quando o valor atual for maior que o próximo
            crie um array com 15 números inteiros não ordenados
            aplique a função bubbleSort no array
            imprima o array ordenado
"""

import random

# Função Bubble Sort
def bubbleSort(array):
    n = len(array)

    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                # troca
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

# Criando array com 15 números aleatórios
numeros = [random.randint(1, 100) for _ in range(15)]

print("Array original:")
print(numeros)

# Aplicando Bubble Sort
bubbleSort(numeros)

print("\nArray ordenado (Bubble Sort):")
print(numeros)