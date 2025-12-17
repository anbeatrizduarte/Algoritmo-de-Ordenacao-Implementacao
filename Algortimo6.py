# --- QUICK SORT  ---

def quick_sort(sequencia):
    metricas = {'comparacoes': 0, 'movimentacoes': 0}

    def particiona(lista, inicio, fim):
        pivo = lista[fim]
        i = inicio - 1

        for j in range(inicio, fim):
            metricas['comparacoes'] += 1
            if lista[j] <= pivo:
                i += 1

                if i != j:
                    lista[i], lista[j] = lista[j], lista[i]
                    metricas['movimentacoes'] += 1


        if i + 1 != fim:
            lista[i + 1], lista[fim] = lista[fim], lista[i + 1]
            metricas['movimentacoes'] += 1

        return i + 1

    def quicksort_recursivo(lista, inicio, fim):
        if inicio < fim:
            indice_pivo = particiona(lista, inicio, fim)


            quicksort_recursivo(lista, inicio, indice_pivo - 1)

            quicksort_recursivo(lista, indice_pivo + 1, fim)

    quicksort_recursivo(sequencia, 0, len(sequencia) - 1)

    return sequencia, metricas['comparacoes'], metricas['movimentacoes']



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

        lista_ordenada, comps, movs = quick_sort(lista_original.copy())

        print("\n" + "----------")
        print(f"Teste {i + 1}:")
        print(f"Sequência Original: {lista_original}")
        print(f"Sequência Ordenada: {lista_ordenada}")
        print(f"Estatísticas:")
        print(f"Quantidade de Comparações : {comps}")
        print(f"Quantidade de Movimentações: {movs}")