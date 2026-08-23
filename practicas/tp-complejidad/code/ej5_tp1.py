def ContieneSuma(A, n):
    # Si la lista tiene menos de 2 elementos, no hay un par para sumar
    if len(A) < 2:
        return False
        
    A_ordenada = sorted(A)  # Ordeno la lista de menor a mayor
    i = 0
    j = len(A_ordenada) - 1
    
    while i < j:
        suma = A_ordenada[i] + A_ordenada[j]
        
        if suma == n:  # Si la suma de ambos es igual a "n"
            return True
        elif suma > n: # Si es mayor, muevo el puntero j a la izquierda
            j = j - 1
        else:          # Si es menor, muevo el puntero i a la derecha
            i = i + 1
            
    return False