"""
    Microatividade 3 — Selection Sort em Python
        O que a atividade pede

        Você deve criar um script chamado selection.sort.py que:
            crie um array com 15 números inteiros não ordenados
            percorra o array utilizando laços for
            encontre o menor valor a cada iteração
            troque o menor valor com a posição atual
            repita o processo até ordenar todo o array
            imprima o array ordenado ao final
"""
import random


# Criando array com 15 números aleatórios
array = [random.randint(1, 100) for _ in range(15)]

print("Array original:")
print(array)

# Selection Sort
for i in range(len(array)):
    min_index = i

    for j in range(i + 1, len(array)):
        if array[j] < array[min_index]:
            min_index = j

    # troca
    array[i], array[min_index] = array[min_index], array[i]

print("\nArray ordenado (Selection Sort):")
print(array)