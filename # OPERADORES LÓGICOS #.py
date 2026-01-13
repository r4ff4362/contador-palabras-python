# OPERADORES LÓGICOS #

# and (va a devolver true sí y solo sí, ambas afirmaciones son verdaderas)
# or  (va adevolver sí algunas afirmaciones son verdaderas)
# not (devolvera lo opuesto al valor que siga)

# ejemplos:

x = 5
booleano = x > 3 and x < 10
print (booleano)

x = 15
booleano = x > 3 and x < 10
print (booleano)

x = 1
booleano = x > 3 or x < 10
print (booleano)


x = 0
booleano = x >= 0 or x != 10
print (booleano)

x = 0
booleano = x >= 0 and x != 10
print (booleano)

x = 0
booleano = x > 0 and x != 10
print (booleano)

x = 0
booleano = not x == 0
print (booleano)

x = 50
booleano = not x == 0
print (booleano)