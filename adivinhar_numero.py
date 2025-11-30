import random

def advinhar_numero():
    numero_secreto = random.randint(1,100)
    contador = 0

    while True:
        try:
            palpite = int(input("Tente adivinhar o número (1-100): "))
            
            if not 1 <= palpite <= 100:
                raise ValueError("Número fora do intervalo! Digite um número entre 1 e 100.")
            
            contador += 1
            
            if palpite < numero_secreto:
                print("Muito baixo! Tente novamente.")
            elif palpite > numero_secreto:
                print("Muito alto! Tente novamente.")
            else:
                print(f"Parabéns! Você acertou o número {numero_secreto} em {contador} tentativas.")
                break
        
        except ValueError as e:
            print(f"Entrada inválida: {e}")

advinhar_numero()