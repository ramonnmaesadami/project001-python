salario = float(input('Qual é o salário do funcionário? R$ '))
reajuste = salario*15/100
novoSalario = salario+reajuste
print('-'*12)
print('O salário atual do funcionário é R$ {:.2f}, aplicando um reajuste de 15% o novo salário é R$ {:.2f}.'.format(salario, novoSalario))
print('-'*12)
