import math
#from math import sqrt
from math import trunc
catetoOposto = float(input('Informe o cateto oposto do triângulo -> '))
catetoAdjancente = float(input('Informe o cateto adjancente do triângulo -> '))
hipotenusa = math.hypot(catetoOposto,catetoAdjancente)

print('-'*12)
print('A hipotenusa do triângulo retângulo é {:.2f}.'.format(hipotenusa))
print('-'*12)