# --- SHELL SORT ---

def shell_sort(lista):
    n = len(lista)
    num_testes = 0
    num_trocas = 0

    diferenca = n // 2

    while diferenca > 0:
        for i in range(diferenca, n):
            chave = lista[i]
            j = i

            while j >= diferenca:
                num_testes += 1

                if lista[j - diferenca] > chave:
                    lista[j] = lista[j - diferenca]
                    num_trocas += 1
                    j -= diferenca
                else:
                    break
            
            if j != i:
                lista[j] = chave
                num_trocas += 1

        diferenca //= 2

    return lista, num_testes, num_trocas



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
        lista_ordenada, testes, trocas = shell_sort(lista_original.copy())

        print("\n" + "----------")
        print(f"Teste {i + 1}:")
        print(f"Lista Original: {lista_original}")
        print(f"Lista Ordenada: {lista_ordenada}")
        print(f"Contagem:")
        print(f"Quantidade de Testes : {testes}")
        print(f"Quantidade de Trocas : {trocas}")