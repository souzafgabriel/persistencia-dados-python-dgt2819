"""
    Microatividade 1 — Ordenação de array utilizando Python
        O que a atividade pede

        Você deve criar um script chamado array.sort.py que:
            crie um array com 15 números inteiros aleatórios e não ordenados
            ordene em ordem crescente utilizando o método sort()
            imprima o array ordenado
            ordene em ordem decrescente utilizando sort(reverse=True)
            imprima o array ordenado novamente
            crie um array de strings
            repita a ordenação crescente e decrescente com esse array
"""

import random

# Array de números inteiros aleatórios
numeros = [random.randint(1, 100) for _ in range(15)]

print("Array original de números:")
print(numeros)

# Ordenação crescente
numeros.sort()
print("\nArray de números em ordem crescente:")
print(numeros)

# Ordenação decrescente
numeros.sort(reverse=True)
print("\nArray de números em ordem decrescente:")
print(numeros)

# Array de strings
dados_pessoais = ["nome", "dataNascimento", "cpf", "rg"]

print("\nArray original de strings:")
print(dados_pessoais)

# Ordenação crescente
dados_pessoais.sort()
print("\nArray de strings em ordem crescente:")
print(dados_pessoais)

# Ordenação decrescente
dados_pessoais.sort(reverse=True)
print("\nArray de strings em ordem decrescente:")
print(dados_pessoais)