#PROGRAMA2
#LIZETHELANDINRIOS
respuesta = "x"
while (respuesta != "n") or (respuesta != "N"):
    respuesta = input("leer ciudades")
    respuesta = input("¿Deseas continuar [S][N]?")
    if (respuesta == "N") or (respuesta == "n"):
        break
print("Programa terminado")