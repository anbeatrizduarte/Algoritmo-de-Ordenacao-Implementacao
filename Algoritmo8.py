# --- COUNTING SORT ---

def counting_sort(sequencia):
    n = len(sequencia)
    metricas = {'operacoes': 0, 'movimentacoes': 0}


    if n == 0:
        return sequencia, 0, 0

    valor_maximo = max(sequencia)
    metricas['operacoes'] += n 
    
    vetor_contagem = [0] * (valor_maximo + 1)
    vetor_saida = [0] * n

    for num in sequencia:
        vetor_contagem[num] += 1
        metricas['operacoes'] += 1

    
    for i in range(1, valor_maximo + 1):
        vetor_contagem[i] += vetor_contagem[i - 1]
        metricas['operacoes'] += 1

    for i in range(n - 1, -1, -1):
        num = sequencia[i]
        
        posicao = vetor_contagem[num] - 1
        vetor_saida[posicao] = num
        metricas['movimentacoes'] += 1

        vetor_contagem[num] -= 1
        metricas['operacoes'] += 1

    return vetor_saida, metricas['operacoes'], metricas['movimentacoes']



# --- EXECUÇÃO ---



if __name__ == "__main__":

    lista_testes = [
        [12, 42, 83, 25, 67, 71, 3, 4, 94, 53],
        [100, 48, 19, 61, 86, 33, 13, 43, 84, 28],
        [81, 60, 6, 49, 40, 41, 38, 64, 44, 36],
        [45, 27, 11, 89, 63, 39, 9, 58, 52, 17],
        [88, 77, 26, 62, 30, 96, 56, 65, 98, 99],
        [76, 73, 16, 95, 35, 87, 68, 69, 51, 92],
        [37, 75, 90, 82, 8, 18, 23, 93, 57, 10],
        [15, 97, 14, 29, 7, 24, 31, 59, 78, 85],
        [5, 70, 55, 91, 47, 72, 2, 20, 34, 74],
        [50, 66, 32, 22, 54, 79, 21, 1, 80, 46]  
    ]

    for i, lista_original in enumerate(lista_testes):

        lista_ordenada, ops, movs = counting_sort(lista_original.copy())

        print("\n" + "----------")
        print(f"Teste {i + 1}:")
        print(f"Sequência Original: {lista_original}")
        print(f"Sequência Ordenada: {lista_ordenada}")
        print(f"Estatísticas:")
        print(f"Quantidade de Operações   : {ops}")
        print(f"Quantidade de Movimentações: {movs}")