print("digite la cantidad de horas trabajadas")
horas_trabajadas = int(input(">"))


print("digite el costo por hora")
costo_horas_trabajadas = int(input(">")) 

ganancia_total= horas_trabajadas * costo_horas_trabajadas

print(f"""
      segun:
      horas trabajadas:{horas_trabajadas}
      costo por hora:{costo_horas_trabajadas}
      ganancia total:{horas_trabajadas * costo_horas_trabajadas}
      """)


if ganancia_total>1000000:
    print("eres muy bueno ahora eres millonario felicidades")
elif ganancia_total >= 500000:
    print("vas por mitad de camino ya casi llegas vamos tu puedes!")
else:
    print("muy mal has ganado un salario insufuciente ere el peor trabajador eres el masm perezoso muy mal seras despedido largate ahora tonto")
    
