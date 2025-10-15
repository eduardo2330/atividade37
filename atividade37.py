# Validação de CPF Simples
# Peça ao usuário para digitar um CPF (apenas números). 
# Se ele tiver exatamente 11 dígitos, exiba “CPF válido.” 
# Caso contrário, exiba “CPF inválido.”
cpf = str(input("digite seu CPF: "))

if len(cpf) == 14 :
    print("CPF valido")
else:
    print("cpf invalido")