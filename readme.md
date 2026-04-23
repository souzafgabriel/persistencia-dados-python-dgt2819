# Persistência de Dados com Python

Trabalho prático da disciplina **DGT2819 - Persistência de Dados com Python**.

## Objetivo

Aplicar conceitos de:

* Ordenação de dados
* Manipulação de listas
* Leitura de arquivos
* Escrita em arquivos
* Comparação de algoritmos de ordenação

---

## Estrutura do Projeto

```
.
├── array.sort.py
├── bubble.sort.py
├── selection.sort.py
├── ler.txt.py
├── escrever.txt.py
├── kdd.py
├── entrada.txt
├── palavras_ordenadas.txt
├── loremipsum.txt
├── texto.txt
```

---

## Microatividades

### Microatividade 1 — Ordenação com sort()

Ordenação de listas utilizando o método nativo `sort()` do Python, em ordem crescente e decrescente.

### Microatividade 2 — Bubble Sort

Implementação do algoritmo Bubble Sort para ordenação de listas.

### Microatividade 3 — Selection Sort

Implementação do algoritmo Selection Sort para ordenação de listas.

### Microatividade 4 — Leitura de arquivo

Leitura de dados a partir de um arquivo `.txt`, utilizando diferentes abordagens.

### Microatividade 5 — Escrita em arquivo

Criação de arquivo e escrita de dados utilizando listas.

---

## Trabalho Final (kdd.py)

O arquivo `kdd.py` realiza:

* Leitura de um arquivo `.txt`
* Separação do conteúdo em palavras
* Armazenamento em lista
* Ordenação utilizando:

  * Bubble Sort
  * Selection Sort
  * sort() nativo
* Medição do tempo de execução de cada método
* Geração de um novo arquivo com as palavras ordenadas

---

## Como executar

1. Certifique-se de ter o Python instalado
2. No terminal, execute:

```
python kdd.py
```

---

## Arquivos de entrada e saída

* Entrada: `entrada.txt`
* Saída: `palavras_ordenadas.txt`

Caso o arquivo de entrada não exista, ele será criado automaticamente.

---

## Observações

* O método `sort()` apresenta melhor desempenho em comparação aos algoritmos implementados manualmente.
* Os algoritmos Bubble Sort e Selection Sort foram utilizados para fins didáticos.

---

## Licença

Uso acadêmico.
