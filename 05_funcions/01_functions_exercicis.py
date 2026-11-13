###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
def saludar_a(nom, salutacio="Hola"):
  print(f"{salutacio} {nom}!")

saludar_a("Junkai")
saludar_a("XDD", "Buenas")

# Exercici 2: Parell o senar
def es_parell(numero):
  return numero % 2 == 0

print(es_parell(4))  
print(es_parell(7))  

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
  suma = 0
  for numero in numeros:
    suma += numero
  return suma / len(numeros)

print(mitjana([1, 52, 34, 33, 22]))

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
  suma = 0
  for numero in args:
    suma += numero
  return suma
print(sumar_tot(1, 2))
print(sumar_tot(1, 2, 3, 4, 5))
print(sumar_tot(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero, limit=10):
  for i in range(1, limit + 1):
    print(f"{numero} x {i} = {numero * i}")

taula_multiplicar(3)
taula_multiplicar(5, 3)

# Exercici 6: Informació amb **kwargs
print("\nExercici 6:")
def mostrar_perfil(**kwargs):
  for clau, valor in kwargs.items():
    print(f"{clau}: {valor}")

mostrar_perfil(nom="Junkai", edat=20, grau="Enginyeria de Electrónica de Telecomunicació")

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.
