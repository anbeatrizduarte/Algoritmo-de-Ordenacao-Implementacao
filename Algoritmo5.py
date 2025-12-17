# --- MERGE SORT ---

def merge_sort(sequencia):
    
    metricas = {'comparacoes': 0, 'movimentacoes': 0}

    def mesclar(sub_esq, sub_dir):
        i = j = k = 0
        resultado = [0] * (len(sub_esq) + len(sub_dir))

        while i < len(sub_esq) and j < len(sub_dir):
            metricas['comparacoes'] += 1

            if sub_esq[i] <= sub_dir[j]:
                resultado[k] = sub_esq[i]
                i += 1
            else:
                resultado[k] = sub_dir[j]
                j += 1

            metricas['movimentacoes'] += 1
            k += 1

        while i < len(sub_esq):
            resultado[k] = sub_esq[i]
            metricas['movimentacoes'] += 1
            i += 1
            k += 1

        while j < len(sub_dir):
            resultado[k] = sub_dir[j]
            metricas['movimentacoes'] += 1
            j += 1
            k += 1

        return resultado

    def dividir_e_ordenar(array_atual):
        if len(array_atual) <= 1:
            return array_atual

        ponto_medio = len(array_atual) // 2

        metade_esquerda = dividir_e_ordenar(array_atual[:ponto_medio])
        metade_direita = dividir_e_ordenar(array_atual[ponto_medio:])

        return mesclar(metade_esquerda, metade_direita)

    sequencia_ordenada = dividir_e_ordenar(sequencia)

    return sequencia_ordenada, metricas['comparacoes'], metricas['movimentacoes']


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

        lista_ordenada, comps, movs = merge_sort(lista_original.copy())

        print("\n" + "----------")
        print(f"Teste {i + 1}:")
        print(f"Sequência Original: {lista_original}")
        print(f"Sequência Ordenada: {lista_ordenada}")
        print(f"Estatísticas:")
        print(f"Quantidade de Comparações : {comps}")
        print(f"Quantidade de Movimentações: {movs}")