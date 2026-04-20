largura = float(input('Largura da parede em metros? '))
altura = float(input('Altura da parede em metros? '))
area = largura * altura
rendimentoAreaPorLitroTinta = 2
qtdTinta = area / rendimentoAreaPorLitroTinta
print('-'*12)
print('Sua parede tem dimensão de {} X {} e sua área é {}m².'.format(largura, altura, area))
print('Para pintar essa parede, você precisará de {} litros de tinta.'.format(qtdTinta))
print('-'*12)
