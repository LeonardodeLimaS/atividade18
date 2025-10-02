# Crie um dicionário chamado notas com as chaves: Matemática, Português, História. Atribua valores (notas) e exiba a média.

notas = {'matematica': float(input("Digite a nota de matematica: ")), 'portugues': float(input("Digite a nota de portugues: ")), 'historia': float(input("Digite a nota de historia: "))}

soma = (notas['matematica'] + notas['portugues'] + notas['historia'])

media= soma/3
media2 = round(media)
print("A média é: ", media2, "😊")

print("BORA BILL")
