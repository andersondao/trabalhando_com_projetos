def verificar_cpf(cpf):
    if not cpf.isdigit():
        return "Erro: O CPF deve conter apenas números."
    else:
        if len(cpf) != 11:
            return "Erro: O CPF deve ter exatamente 11 dígitos."
        else:
            return "CPF válido"

cpf = input("Digite seu CPF: ")
print(verificar_cpf(cpf))
