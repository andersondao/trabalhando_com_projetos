conta = float(input("Digite o valor da conta: "))
porcentagem = float(input("Digite a porcentagem da gorgeta: "))

gorgeta = conta*(porcentagem * 0.01)
total = conta + gorgeta

print(f"Valor da gorgeta: R$ {gorgeta:.2f}")
print(f"Total a pagar: R$ {total:.2f}")