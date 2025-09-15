#PRGRAMA4
#LIZETHELANDINRIOS
respuesta = "x"
while (respuesta != "n") or (respuesta != "N"):
    num=int(input("Ingresa numero"))
    doble=num*2
    print("El doble es",doble)
    respuesta = input("¿Deseas continuar [S][N]?")
    if (respuesta == "N") or (respuesta == "n"):
        break
print("Programa terminado")