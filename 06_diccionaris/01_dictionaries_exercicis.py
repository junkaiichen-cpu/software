###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.
estudiant = {
  "nom": "Anna",
  "edat": 19,
  "assignatures": ["FES", "Catalán", "Bio"]
}
print(estudiant)

# Exercici 2: Accedir i modificar
print(estudiant["assignatures"][2]) 
estudiant["edat"] = 20
print(estudiant["edat"])

# Exercici 3: Afegir i eliminar
estudiant["grau"] = "Enginyeria de Sistemes de Telecomunicació"
del estudiant["edat"]
print(estudiant)

# Exercici 4: Comprovar claus
print("nom" in estudiant)    # True
print("email" in estudiant)  # False

# Exercici 5: Recórrer un diccionari
for clau, valor in estudiant.items():
  print(f"{clau}: {valor}")

# Exercici 6: Comptar paraules
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
recompte = {}
for paraula in paraules:
  if paraula in recompte:
    recompte[paraula] += 1
  else:
    recompte[paraula] = 1
print(recompte)  
