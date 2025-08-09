print("introduce el primer numero")
numero1 = float(input(">"))



print("introduce el segundo numero")
numero2 = float(input(">"))


suma = numero1 + numero2

resta = numero1 - numero2

multiplicacion = numero1 * numero2

if numero2 != 0:
  division = numero1 / numero2
else:
    division = "no existe"  

division = numero1 / numero2

print(f"""
      suma:{suma}
      resta:{resta}
      multiplicacion:{multiplicacion}
      division:{division}
      """)


