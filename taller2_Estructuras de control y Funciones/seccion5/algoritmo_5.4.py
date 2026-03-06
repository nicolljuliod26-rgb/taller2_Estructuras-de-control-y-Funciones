def es_palindromo(texto):
    limpio = ""
    for c in texto.lower():
        if c.isalnum():
            limpio += c
    return limpio == limpio[::-1]

texto = input("Ingresa una palabra o frase: ")
if es_palindromo(texto):
    print(f'"{texto}" ES un palíndromo.')
else:
    print(f'"{texto}" NO es un palíndromo.')