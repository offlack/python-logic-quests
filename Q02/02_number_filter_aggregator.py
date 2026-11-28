nrs = [-4, -3, -2, 0, -1, 2, 3, 4, 0]
nrs_negativos = 0
lista_negativos = []
nrs_positivos_pares = 0

for num in nrs: # evalua cada item = 'num' de la lista momentaneamente
	if (num > 0) and (num % 2) == 0: # pasar positivos y pares
		nrs_positivos_pares += num 
	elif num < 0: # pasar negativos
		nrs_negativos += 1 # contador de negativos
		lista_negativos.append(num) 
print(f">>> Suma de Números Positivos Pares: {nrs_positivos_pares}")
print(f">>> Cantidad de Números Negativos: {nrs_negativos} = {lista_negativos}")