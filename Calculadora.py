"""Calculadora Básica en Python"""
print("BIENVENIDO A LA CALCULADORA BÁSICA EN PYTHON")

n1 = input("Ingrese el primer número: ")
n2 = input("Ingrese el segundo número: ")

# aca aclara con el "int" que lo que se ingresa es un numero entero, sino lo toma como texto y no se pueden hacer las operaciones matematicas.

n1 = int(n1)
n2 = int(n2)

suma = n1 + n2
resta = n1 - n2
multipli = n1 * n2
div = n1 / n2

mensaje = f"""
Para los números {n1} y {n2}:
La suma es: {suma}.
La resta es: {resta}.
La multiplicacion es: {multipli}.
La divison es: {div}.
"""

print(mensaje,
      "Gracias por usar la calculadora, vuelva pronto!")
