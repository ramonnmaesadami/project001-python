qtdDiasAluguel = int(input('Informe a quantidade de dias alugados -> '))
qtdKmRodados = float(input('Informe a quantidade de kms rodados -> '))
valorPorDia = qtdDiasAluguel * 60
valorPorKm = qtdKmRodados * 0.15
valorCustoTotal = valorPorDia + valorPorKm

print('-'*12)
print('Para {} dias alugados e {} kms rodados, o valor do custo total é {:.2f}.'.format(qtdDiasAluguel, qtdKmRodados, valorCustoTotal))
print('-'*12)