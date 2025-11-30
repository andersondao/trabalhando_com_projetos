'''
Sofia é revisora de textos e precisa identificar palavras muito longas em um parágrafo. Textos mais fáceis de ler costumam ter palavras curtas, então ela quer um programa que encontre palavras que tenham mais de 10 letras e as exiba em destaque.

Crie um programa que receba um texto e exiba todas as palavras que possuem mais de 10 letras. Caso nenhuma palavra longa seja encontrada, o programa deve avisar o usuário.
Digite um texto: A programação estruturada facilitou o desenvolvimento de grandes sistemas computacionais
'''
def verificar_palavra(lista_palavras):
    palavras_grandes = []
    for palavra in lista_palavras:
        if len(palavra) > 10:
            palavras_grandes.append(palavra)
    return palavras_grandes


texto = input("Digite um texto: ")
lista_palavras = texto.split()

lista_palavras_grandes = verificar_palavra(lista_palavras)

if len(lista_palavras_grandes) != 0:
    print(f"Palavras longas encontradas: {', '.join(lista_palavras_grandes)}")
else:
    print("Nenhuma palavra longa foi encontrada no texto.")