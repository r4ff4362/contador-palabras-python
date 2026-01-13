      # Estructuras de Control #

# Una estructura de control en Python es un bloque de código que permite controlar el flujo de ejecución de un programa. Estas estructuras determinan qué instrucciones se ejecutarán y en qué orden, basándose en condiciones específicas. #

# Estructuras de decisión (condicionales) 
   # Permiten ejecutar cierto bloque de código si se cumple una condición; de lo contrario, se ejecuta otro bloque:

edad = 18
if edad >= 18:
     print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")

    # También puedes usar elif para múltiples condiciones:

    nota = 7
if nota >= 9:
    print("Excelente")
elif nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

#Bucles (loops)#
# Permiten ejecutar un bloque de código repetidamente mientras se cumpla una condición o hasta que una condición se vuelva falsa.

  # Ejemplo con while:

contador = 0
while contador < 5:
    print("Contador:", contador)
    contador += 1

  # Ejemplo con for:

  frutas = ["manzana", "banana", "pera"]
for fruta in frutas:
    print("Me gusta la", fruta)


# Estructuras de control de excepciones
  # Permiten manejar errores y excepciones en un programa, controlando cómo se gestionan los errores cuando ocurren durante la ejecución.

# Ejemplo:

try:
    numero = int(input("Ingresa un número: "))
    resultado = 10 / numero
    print("Resultado:", resultado)
except ValueError:
    print("Error: Debes ingresar un número válido.")
except ZeroDivisionError:
    print("Error: No se puede dividir por cero.")
finally:
    print("Fin del programa.")

## Condicionales en Python
 #Las estructuras de control condicionales en Python permiten ejecutar diferentes bloques de código dependiendo de si se cumplen ciertas condiciones o no.

# Sintaxis general:
if (si pasa o se cumpliera tal....) condicion_1:
    # Código a ejecutar si la condicion_1 es verdadera
elif ( si pasara o si se cumpliera otra condicion ) condicion_2:
    # Código a ejecutar si la condicion_2 es verdadera
else: ( si no se cumple ninguna de la dos es....true)
    # Código a ejecutar si ninguna de las condiciones anteriores es verdadera

Ejemplos concretos: 

✅ Ejemplo 1: Clasificación de edad

edad = 16

if edad >= 18:
    print("Eres mayor de edad.")
elif edad >= 13:
    print("Eres adolescente.")
else:
    print("Eres niño.")
Resultado: Eres adolescente.

✅ Ejemplo 2: Evaluación de nota

nota = 4

if nota >= 9:
    print("Excelente")
elif nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")
🔹 Resultado: Desaprobado

✅ Ejemplo 3: Verificación de usuario

usuario = "admin"

if usuario == "admin":
    print("Acceso total concedido.")
elif usuario == "invitado":
    print("Acceso limitado.")
else:
    print("Usuario no reconocido.")
🔹 Resultado: Acceso total concedido.

#⚡ Condicionales ternarias en Python #
# Las condicionales ternarias en Python son una forma concisa de expresar una estructura condicional en una sola línea.

 # 📌 Nota: Se utilizan principalmente para asignar valores a una variable en función de una condición.
 # 🧱 Sintaxis general:
# valor_si_condicion_verdadera if condicion else valor_si_condicion_falsa
Ejemplos concretos: 

✅ Ejemplo 1: Evaluar si un número es positivo o negativo

x = -5
resultado = "positivo" if x > 0 else "negativo"
print(resultado)
🔹 Resultado: negativo

✅ Ejemplo 2: Verificar si una persona puede votar 

edad = 17
puede_votar = "Sí" if edad >= 18 else "No"
print("¿Puede votar?", puede_votar)
🔹 Resultado: ¿Puede votar? No

✅ Ejemplo 3: Comparar dos valores

a = 10
b = 20
mayor = a if a > b else b
print("El mayor es:", mayor)
🔹 Resultado: El mayor es: 20


# 🔁 Bucle en Python
Los bucles en Python son estructuras de control que permiten ejecutar repetidamente un bloque de código mientras se cumpla una condición o hasta que una condición se vuelva falsa.

# 🧱 Sintaxis general

🔸 Bucle while

while condicion:
    # Código a ejecutar mientras la condición sea verdadera
🔸 Bucle for

for indice in range(cantidad):
    # Código a ejecutar en cada iteración
🔍 Ejemplos concretos

✅ Ejemplo 1: Bucle while para contar hasta 5

contador = 1
while contador <= 5:
    print("Contador:", contador)
    contador += 1
🔹 Resultado:
Contador: 1
Contador: 2
Contador: 3
Contador: 4
Contador: 5

✅ Ejemplo 2: Bucle for para recorrer una lista

colores = ["rojo", "verde", "azul"]
for color in colores:
    print("Color:", color)
🔹 Resultado:
Color: rojo
Color: verde
Color: azul

✅ Ejemplo 3: Bucle for con range

for i in range(3):
    print("Iteración número", i)
🔹 Resultado:
Iteración número 0
Iteración número 1
Iteración número 2

# ⚠️ Manejo de excepciones en Python: 
# Las estructuras de control de manejo de excepciones en Python permiten manejar errores y excepciones que pueden ocurrir durante la ejecución de un programa.

# 🧱 Sintaxis general:

try:
    # Código que puede generar una excepción
except TipoDeExcepcion as nombre_variable:
    # Código para manejar la excepción
finally:
    # Código que siempre se ejecuta, OPCIONAL

# 🔍 Ejemplos concretos
✅ Ejemplo 1: División por cero

try:
    resultado = 10 / 0
except ZeroDivisionError as error:
    print("Error:", error)
finally:
    print("Operación finalizada.")
🔹 Resultado:
Error: division by zero
Operación finalizada.

# ✅ Ejemplo 2: Conversión de texto a número

entrada = "abc"
try:
    numero = int(entrada)
except ValueError as e:
    print("No se puede convertir a entero:", e)
finally:
    print("Fin del intento de conversión.")
🔹 Resultado:
No se puede convertir a entero: invalid literal for int() with base 10: 'abc'
Fin del intento de conversión.

# ✅ Ejemplo 3: Acceso a índice inexistente

lista = [1, 2, 3]
try:
    print(lista[5])
except IndexError as e:
    print("Índice fuera de rango:", e)
finally:
    print("Intento de acceso completado.")
🔹 Resultado:
Índice fuera de rango: list index out of range
Intento de acceso completado.

 # 🧭 Palabras clave para control de flujo: 
 # Forman parte del conjunto de herramientas que Python proporciona para controlar el flujo de ejecución y la lógica del programa.

# 🧱 Sintaxis y ejemplos

🔸# break: interrumpe el bucle inmediatamente

for i in range(5):
    if i == 3:
        break
    print(i)
🔹 Resultado:
0
1
2
🔸 # continue: salta a la siguiente iteración sin ejecutar el resto del bloque

for i in range(5):
    if i == 3:
        continue
    print(i)
🔹 Resultado:
0
1
2
4
🔸 # pass: no hace nada; se usa como marcador de posición

x = 10
if x > 5:
    pass  # Aquí podrías agregar lógica más adelante
else:
    print("x es menor o igual a 5")
🔹 Resultado:
(no imprime nada, pero el programa sigue funcionando)

