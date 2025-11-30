'''
Lucas quer criar um jogo de pedra, papel e tesoura para jogar contra o computador. Ele precisa de um programa que permita ao usuário escolher uma opção e depois exiba o resultado da partida.

Crie um programa que permita ao usuário escolher entre pedra, papel ou tesoura. O computador escolherá aleatoriamente uma opção. O programa deve exibir quem venceu a partida. Lembrando que:

Pedra ganha de Tesoura (Pedra quebra Tesoura);
Tesoura ganha de Papel (Tesoura corta Papel);
Papel ganha de Pedra (Papel cobre Pedra);
Se ambos escolherem a mesma opção, é um empate.
'''
import random

def jogar(usuario):
    opcoes = ["pedra", "papel", "tesoura"]
    computador = random.choice(opcoes)
    print(f"Computador escolheu: {computador}\nVocê escolheu: {usuario}")
    if computador == usuario:
        print("Empate")
    elif usuario == "pedra":
        if computador == "tesoura":
            print("Você ganhou!")
        else:
            print("Você perdeu")
    elif usuario == "papel":
        if computador == "pedra":
            print("Você ganhou")
        else:
            print("Você perdeu")
    elif usuario == "tesoura":
        if compile == "papel":
            print("Você ganhou")
        else:
            print("Você perdeu")    
    else:
        print("Você não digitou uma opção válida")

escolha = input("Escolha: pedra, papel ou tesoura: ")
escolha = escolha.lower()
jogar(escolha)


