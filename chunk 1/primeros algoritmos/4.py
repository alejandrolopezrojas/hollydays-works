entrada = input("¿tiene entrada? (s/n): ").lower()
if entrada == "s":
    entrada = True
else:
    entrada = False

edad = input("¿mayor de edad? (s/n): ").lower()
if edad == "s":
    edad = True
else:
    edad = False
if entrada and edad:
    print("puede entrar")
else:
    print("acceso denegado") 

































