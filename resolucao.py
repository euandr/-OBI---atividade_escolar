# Sabemos que Cibele nasceu antes de Camila e Celeste nasceu depois de Camila.
#  cibele > camila > celeste
# Dados três números inteiros indicando as idades das irmãs, escreva um programa para determinar a idade de Camila.

idade1 = int(input("Digite a idade da primeira irmã: "))
idade2 = int(input("Digite a idade da segunda irmã: "))
idade3 = int(input("Digite a idade da terceira irmã: "))

idades = [idade1, idade2, idade3]
idades.sort()

print(f"A idade de Camila é: {idades[1]}")
