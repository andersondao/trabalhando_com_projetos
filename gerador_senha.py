import random
import string

def gerar_senha():
    letras_maiusculas = string.ascii_uppercase
    letras_minusculas = string.ascii_lowercase
    numeros = string.digits
    caracteres_especiais = "!@#$%&*"
    senha = [
        random.choice(letras_maiusculas),
        random.choice(letras_minusculas),
        random.choice(numeros),
        random.choice(caracteres_especiais)
    ]

    todos_caracteres = letras_maiusculas + letras_minusculas + numeros + caracteres_especiais
    senha.extend(random.choices(todos_caracteres, k=8))
    random.shuffle(senha)
    return "".join(senha)

print(f"Senha gerada: {gerar_senha()}")