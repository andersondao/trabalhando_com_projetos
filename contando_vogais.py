def contar_vogais(texto):
    contador = 0
    vogais = "aeiou"
    for char in texto.lower():
        if char in vogais:
            contador += 1
    
    return contador

texto = input("Digite um texto: ")
print(f"O texto contém {contar_vogais(texto)} vogais.")




