"""
Benchmark: seek(0) vs Fechar e Reabrir arquivo
Comparando a eficiência de cada método
"""

import timeit
import time

def metodo_com_seek():
    """Método usando seek(0) para voltar ao início"""
    arquivo = open("loremipsum.txt", "r")
    conteudo = arquivo.read()
    arquivo.seek(0)  # Volta ao início
    primeira_linha = arquivo.readline()
    # arquivo.close()
    return conteudo, primeira_linha

def metodo_fechar_reabrir():
    """Método fechando e reabrindo o arquivo"""
    # # Primeira leitura
    arquivo = open("loremipsum.txt", "r")
    conteudo = arquivo.read()
    arquivo.close()
    
    # Segunda leitura (reabrindo)
    arquivo = open("loremipsum.txt", "r")
    primeira_linha = arquivo.readline()
    arquivo.close()
    
    return conteudo, primeira_linha

def metodo_with_seek():
    """Método WITH com seek(0)"""
    with open("loremipsum.txt", "r") as arquivo:
        conteudo = arquivo.read()
        arquivo.seek(0)
        primeira_linha = arquivo.readline()
    return conteudo, primeira_linha

def metodo_with_reabrir():
    """Método WITH fechando e reabrindo"""
    with open("loremipsum.txt", "r") as arquivo:
        conteudo = arquivo.read()
    
    with open("loremipsum.txt", "r") as arquivo:
        primeira_linha = arquivo.readline()
    
    return conteudo, primeira_linha

def benchmark_comparativo():
    """Compara todos os métodos com medição precisa"""
    
    print("="*70)
    print("📊 BENCHMARK: seek(0) vs Fechar/Reabrir arquivo")
    print("="*70)
    
    # Preparar arquivo de teste
    preparar_arquivo_teste()
    
    # Número de execuções para o teste
    numero_execucoes = 1000
    
    print(f"\n🔬 Executando {numero_execucoes} iterações de cada método...\n")
    
    # Método 1: Seek tradicional
    tempo1 = timeit.timeit(metodo_com_seek, number=numero_execucoes)
    
    # Método 2: Fechar e reabrir
    tempo2 = timeit.timeit(metodo_fechar_reabrir, number=numero_execucoes)
    
    # Método 3: WITH + Seek
    tempo3 = timeit.timeit(metodo_with_seek, number=numero_execucoes)
    
    # Método 4: WITH + Reabrir
    tempo4 = timeit.timeit(metodo_with_reabrir, number=numero_execucoes)
    
    # Exibir resultados
    print("="*70)
    print("📈 RESULTADOS (tempo total para 1.000 execuções)")
    print("="*70)
    
    resultados = {
        "1. Seek tradicional": tempo1,
        "2. Fechar/Reabrir tradicional": tempo2,
        "3. WITH + Seek": tempo3,
        "4. WITH + Fechar/Reabrir": tempo4
    }
    
    # Ordenar do mais rápido ao mais lento
    resultados_ordenados = sorted(resultados.items(), key=lambda x: x[1])
    
    for metodo, tempo in resultados_ordenados:
        print(f"{metodo:<35}: {tempo:.4f} segundos")
    
    # Calcular diferenças
    mais_rapido = resultados_ordenados[0][1]
    mais_lento = resultados_ordenados[-1][1]
    
    print("\n" + "="*70)
    print("📊 ANÁLISE COMPARATIVA")
    print("="*70)
    
    print(f"\n🏆 Método MAIS RÁPIDO: {resultados_ordenados[0][0]}")
    print(f"🐌 Método MAIS LENTO: {resultados_ordenados[-1][0]}")
    print(f"⚡ Diferença: {(mais_lento/mais_rapido):.2f}x mais lento")
    
    # Comparar seek vs reabrir
    tempo_seek = (tempo1 + tempo3) / 2  # Média dos métodos com seek
    tempo_reabrir = (tempo2 + tempo4) / 2  # Média dos métodos que reabrem
    
    print(f"\n📊 MÉDIA DOS MÉTODOS COM SEEK: {tempo_seek:.4f}s")
    print(f"📊 MÉDIA DOS MÉTODOS QUE REABREM: {tempo_reabrir:.4f}s")
    
    if tempo_seek < tempo_reabrir:
        vantagem = ((tempo_reabrir - tempo_seek) / tempo_reabrir) * 100
        print(f"\n✅ SEEK é {vantagem:.1f}% mais rápido que FECHAR/REABRIR")
    else:
        vantagem = ((tempo_seek - tempo_reabrir) / tempo_seek) * 100
        print(f"\n✅ FECHAR/REABRIR é {vantagem:.1f}% mais rápido que SEEK")
    
    return resultados

def teste_detalhado():
    """Teste detalhado mostrando cada operação individualmente"""
    
    print("\n" + "="*70)
    print("🔬 TESTE DETALHADO (análise por operação)")
    print("="*70)
    
    preparar_arquivo_teste()
    
    # Teste com seek
    print("\n📌 MÉTODO COM SEEK(0):")
    inicio = time.perf_counter()
    
    arquivo = open("loremipsum.txt", "r")
    t1 = time.perf_counter()
    conteudo = arquivo.read()
    t_read = time.perf_counter() - t1
    
    t2 = time.perf_counter()
    arquivo.seek(0)
    t_seek = time.perf_counter() - t2
    
    t3 = time.perf_counter()
    primeira_linha = arquivo.readline()
    t_readline = time.perf_counter() - t3
    
    arquivo.close()
    tempo_total = time.perf_counter() - inicio
    
    print(f"  ⏱️  read()      : {t_read:.8f} segundos")
    print(f"  ⏱️  seek(0)     : {t_seek:.8f} segundos")
    print(f"  ⏱️  readline()  : {t_readline:.8f} segundos")
    print(f"  ⏱️  TOTAL       : {tempo_total:.8f} segundos")
    
    # Teste com fechar/reabrir
    print("\n📌 MÉTODO FECHAR/REABRIR:")
    inicio = time.perf_counter()
    
    t1 = time.perf_counter()
    arquivo = open("loremipsum.txt", "r")
    conteudo = arquivo.read()
    arquivo.close()
    t_primeira = time.perf_counter() - t1
    
    t2 = time.perf_counter()
    arquivo = open("loremipsum.txt", "r")
    primeira_linha = arquivo.readline()
    arquivo.close()
    t_segunda = time.perf_counter() - t2
    
    tempo_total = time.perf_counter() - inicio
    
    print(f"  ⏱️  1ª abertura + read()    : {t_primeira:.8f} segundos")
    print(f"  ⏱️  2ª abertura + readline(): {t_segunda:.8f} segundos")
    print(f"  ⏱️  TOTAL                    : {tempo_total:.8f} segundos")
    
    # Comparação
    print("\n" + "="*70)
    diferenca = abs(tempo_total - (t_read + t_seek + t_readline))
    print(f"💡 Diferença entre os métodos: {diferenca:.8f} segundos")

def preparar_arquivo_teste():
    """Prepara um arquivo de teste adequado"""
    import os
    
    # Criar um arquivo maior para teste significativo
    conteudo_teste = """Linha 1: Este é um arquivo de teste para benchmark
Linha 2: Comparando o desempenho entre seek(0) e fechar/reabrir
Linha 3: Quanto maior o arquivo, mais perceptível a diferença
Linha 4: Adicionando mais linhas para tornar o teste mais realista
Linha 5: Python é uma linguagem incrível para processamento de arquivos
Linha 6: Seek é geralmente mais rápido pois mantém o arquivo aberto
Linha 7: Fechar e reabrir envolve mais chamadas ao sistema operacional
Linha 8: Em arquivos pequenos a diferença é mínima
Linha 9: Em arquivos grandes, seek mostra sua vantagem
Linha 10: Última linha do arquivo de teste
""" * 1000  # Repetir 1000 vezes para um arquivo maior
    
    with open("loremipsum.txt", "w", encoding="utf-8") as f:
        f.write(conteudo_teste)
    
    # Mostrar tamanho do arquivo
    tamanho = os.path.getsize("loremipsum.txt")
    print(f"\n📁 Arquivo de teste criado: {tamanho:,} bytes ({tamanho/1024:.1f} KB)")

def demonstracao_pratica():
    """Demonstração prática mostrando o funcionamento"""
    
    print("\n" + "="*70)
    print("🎯 DEMONSTRAÇÃO PRÁTICA")
    print("="*70)
    
    preparar_arquivo_teste()
    
    print("\n📌 EXEMPLO COM SEEK(0):")
    print("-" * 70)
    arquivo = open("loremipsum.txt", "r")
    
    print("1. Lendo conteúdo completo...")
    conteudo = arquivo.read()
    print(f"   ✅ Conteúdo lido: {len(conteudo)} caracteres")
    
    print("2. Voltando ao início com seek(0)...")
    arquivo.seek(0)
    print("   ✅ Cursor reposicionado")
    
    print("3. Lendo apenas a primeira linha...")
    primeira_linha = arquivo.readline()
    print(f"   ✅ Primeira linha: {primeira_linha[:50]}...")
    
    arquivo.close()
    
    print("\n📌 EXEMPLO FECHANDO E REABRINDO:")
    print("-" * 70)
    
    print("1. Abrindo e lendo conteúdo completo...")
    arquivo = open("loremipsum.txt", "r")
    conteudo = arquivo.read()
    arquivo.close()
    print(f"   ✅ Conteúdo lido: {len(conteudo)} caracteres")
    
    print("2. Fechando e reabrindo o arquivo...")
    arquivo = open("loremipsum.txt", "r")
    print("   ✅ Arquivo reaberto")
    
    print("3. Lendo apenas a primeira linha...")
    primeira_linha = arquivo.readline()
    print(f"   ✅ Primeira linha: {primeira_linha[:50]}...")
    arquivo.close()

# Executar os testes
if __name__ == "__main__":
    print("\n" + "🚀" * 35)
    print("BENCHMARK: SEEK(0) vs FECHAR/REABRIR ARQUIVO")
    print("🚀" * 35)
    
    # Demonstração prática
    demonstracao_pratica()
    
    # Teste detalhado
    teste_detalhado()
    
    # Benchmark completo
    benchmark_comparativo()
    
    print("\n" + "="*70)
    print("💡 CONCLUSÃO:")
    print("="*70)
    print("• O método com seek(0) é geralmente MAIS RÁPIDO")
    print("• seek(0) evita chamadas extras ao sistema operacional")
    print("• Fechar/reabrir é útil quando você precisa 'resetar' o arquivo")
    print("• Para múltiplas leituras do mesmo arquivo, seek é mais eficiente")
    print("• WITH + Seek é a melhor prática (código limpo + performance)")
    print("\n✅ Benchmark concluído com sucesso!")