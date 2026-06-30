#import math
#from math import sqrt
from math import trunc
num = float(input('Informe um número para descobrir a parte inteira -> '))
#raiz = math.sqrt(num)
inteira = trunc(num)

print('-'*12)
#print('A raiz de {:.2f} é {:.2f}.'.format(num, raiz))
print('A parte inteira do número informado {:.2f} é {:.2f}.'.format(num, inteira))
print('-'*12)