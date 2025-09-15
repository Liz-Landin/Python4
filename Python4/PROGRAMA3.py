#PROGRAMA3
#LIZETHELANDINRIOS
respuesta = "x"
tot=0
divi=0
while (respuesta != "n") or (respuesta != "N"):
    cal=int(input("Ingresa calificacion"))
    divi=divi+1
    tot=tot+cal
    respuesta = input("¿Deseas continuar [S][N]?")
    if (respuesta == "N") or (respuesta == "n"):
        break
prom=tot/divi
print("El promedio de la calificacion es: ", prom)
print("Programa terminado")
