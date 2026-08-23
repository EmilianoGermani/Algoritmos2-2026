def intercambiar(vector, i, j):
    aux = vector[i]
    vector[i] = vector[j]
    vector[j] = aux


def ordenar_mitad_menores(vector):
    n = len(vector)
    if n <= 2:
        return vector

    #Posición central y elemento pivote
    mid = (n - 1) // 2
    pivote = vector[mid]

    #Contar cuántos menores al pivote existen en todo el vector
    total_menores = 0
    for i in range(0, n):
        if vector[i] < pivote:
            total_menores += 1

    objetivo_menores = total_menores // 2

    izq_mayores = []
    izq_menores = []
    for i in range(0, mid):
        if vector[i] > pivote:
            izq_mayores.append(i)
        elif vector[i] < pivote:
            izq_menores.append(i)

    der_mayores = []
    der_menores = []
    for i in range(mid + 1, n):
        if vector[i] > pivote:
            der_mayores.append(i)
        elif vector[i] < pivote:
            der_menores.append(i)

    #Cantidad de menores antes de 'mid'
    #Si faltan menores a la izquierda
    while len(izq_menores) < objetivo_menores and len(izq_mayores) > 0 and len(der_menores) > 0:
        pos_izq = izq_mayores.pop()
        pos_der = der_menores.pop()
        intercambiar(vector, pos_izq, pos_der)
        izq_menores.append(pos_izq)

    #Si sobran menores a la izquierda:
    while len(izq_menores) > objetivo_menores and len(izq_menores) > 0 and len(der_mayores) > 0:
        pos_izq = izq_menores.pop()
        pos_der = der_mayores.pop()
        intercambiar(vector, pos_izq, pos_der)

    return vector


if __name__ == "__main__":
    lista = [1, 7, 6, 10, 5, 3, 2, 8, 9, 4]
    print("Vector inicial:", lista)

    resultado = ordenar_mitad_menores(lista)
    print("Vector reordenado:", resultado)
