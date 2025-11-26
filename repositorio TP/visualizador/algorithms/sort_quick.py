# Quicksort iterativo con pila, compatible con el skeleton del repositorio
# Contrato: init(vals), step() -> {"a": int, "b": int, "swap": bool, "done": bool}

items = []
n = 0

# --- ESTADO DEL ALGORITMO ---
stack = []          # Pila de rangos (low, high)
low = 0
high = 0
pivot_index = 0
i = 0
j = 0
fase = "IDLE"       # Puede ser: IDLE, PARTITION, SWAP_IJ, SWAP_PIVOT


def init(vals):
    global items, n, stack, low, high, pivot_index, i, j, fase
    items = list(vals)
    n = len(items)

    stack = []
    if n > 0:
        stack.append((0, n - 1))

    fase = "IDLE"     # listo para tomar el siguiente rango


def step():
    global items, n, stack, low, high, pivot_index, i, j, fase

    # -----------------------------------------
    # Caso TERMINADO
    # -----------------------------------------
    if fase == "DONE":
        return {"done": True}

    # -----------------------------------------
    # Tomar siguiente rango de la pila
    # -----------------------------------------
    if fase == "IDLE":
        if not stack:
            fase = "DONE"
            return {"done": True}

        low, high = stack.pop()

        # Subarray de 0 o 1 elemento → ya está ordenado
        if low >= high:
            return step()

        # Configurar partición
        pivot_index = high
        i = low - 1
        j = low
        fase = "PARTITION"

    # -----------------------------------------
    # Fase de partición (comparar y decidir swaps)
    # -----------------------------------------
    if fase == "PARTITION":

        # Mientras j recorre hasta el pivote
        if j < pivot_index:
            # COMPARACIÓN
            if items[j] <= items[pivot_index]:
                i += 1
                if i != j:
                    # Necesitamos swappear i ↔ j
                    fase = "SWAP_IJ"
                    return {"a": i, "b": j, "swap": True, "done": False}

            # Avanzamos j (sin swap)
            old_j = j
            j += 1
            return {"a": i if i >= low else old_j, "b": old_j, "swap": False, "done": False}

        # Llegamos al pivote → colocar pivote en posición final
        if j == pivot_index:
            i += 1
            fase = "SWAP_PIVOT"
            return {"a": i, "b": pivot_index, "swap": True, "done": False}

    # -----------------------------------------
    # SWAP entre i y j
    # -----------------------------------------
    if fase == "SWAP_IJ":
        # Realizamos el swap
        items[i], items[j] = items[j], items[i]
        # Volver a fase PARTITION y avanzar j
        fase = "PARTITION"
        j += 1
        return {"a": i, "b": j-1, "swap": False, "done": False}

    # -----------------------------------------
    # SWAP FINAL del pivote
    # -----------------------------------------
    if fase == "SWAP_PIVOT":
        # Intercambiar pivote a su posición final
        items[i], items[pivot_index] = items[pivot_index], items[i]

        final = i

        # Agregar subarrays pendientes a la pila
        if final - 1 > low:
            stack.append((low, final - 1))

        if final + 1 < high:
            stack.append((final + 1, high))

        fase = "IDLE"
        return {"a": final, "b": final, "swap": False, "done": False}

    # -----------------------------------------
    return {"done": False}