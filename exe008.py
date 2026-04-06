medida = float(input('Digite um distância em metros: '))
km = medida / 1000
hm = medida / 100
dam = medida / 10
dm = medida * 10
cm = medida * 100
mm = medida * 1000
#print('A medida de {} metros corresponde a {:.0f}cm e {:.0f}mm:'.format(medida, cm, mm))

print('Medida {:.3f}'.format(medida))
print('KM {:.3f}'.format(km))
print('HM {:.3f}'.format(hm))
print('DAM {:.3f}'.format(dam))
print('DM {:.3f}'.format(dm))
print('CM {:.3f}'.format(cm))
print('MM {:.3f}'.format(mm))