import math
#from math import sqrt
from math import trunc
angulo = float(input('Informe um ângulo qualquer -> '))
radianos = math.radians(angulo)
seno = math.sin(radianos)
cosseno = math.cos(radianos)
tangente = math.tan(radianos)

print('-'*12)
print('Ângulo: {:.2f} | Seno: {:.2f} | Coseno: {:.2f} | Tangente: {:.2f}'.format(angulo, seno, cosseno,tangente))
print('-'*12)