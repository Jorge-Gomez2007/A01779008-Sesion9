
frase=(input('Escribe una frase: '))
vocales=0

for i in frase:
    if i.lower() in ['a','e','i','o','u']:
        vocales= vocales +1

print(vocales)
    