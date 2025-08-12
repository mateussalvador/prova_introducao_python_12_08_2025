"""
4 - Faça um programa em Python que simula as operações de um banco. O programa deve apresentar um
menu com as seguintes opções:
1. Depositar (O programa deve pedir o valor a ser depositado e somá-lo ao saldo)
2. Sacar (O programa deve pedir o valor a ser sacado e subtrair do saldo, desde que o valor seja menor ou
igual ao saldo disponível)
3. Consultar Saldo (O programa deve exibir o saldo atual)
4. Sair (O programa termina)
O programa deve manter um saldo inicial de R$ 200.00 e permitir ao usuário realizar operações até que ele
escolha a opção "Sair". Usar funções.
"""

# Função que exibe o menu ao usuário
def menu():
    print("---------- MENU ----------")
    print("1. Depositar")
    print("2. Sacar")
    print("3. Consultar Saldo")
    print("4. Sair\n")

# Função que recebe e valida a opção escolhida pelo usuário.
def recebe_e_valida_opcao():
    while True:
        opcao = input("Informe o número da operação que deseja realizar: ")
        if not opcao.isdigit():
            print("Você deve informar um valor numérico inteiro entre 1 e 4. Tente novamente.")
            continue

        opcao = int(opcao)
        if opcao < 1 or opcao > 4:
            print("Você deve informar um valor numérico inteiro entre 1 e 4. Tente novamente.")
            continue
        return opcao

# Função que recebe e valida o valor a ser depositado ou sacado. 
def recebe_e_valida_valor(operacao):
    while True:
        try:
            valor = float(input(f"Informe o valor do {operacao}: "))
        except (ValueError, TypeError):
            print("Você deve informar um valor numérico. Tente novamente.\n")
            continue

        if valor < 0:
            print("Você deve informar um valor acima de zero. Tente novamente.\n")
            continue

        return valor
        
# Função que realiza o depósito        
def depositar():
    global saldo
    print()
    deposito = recebe_e_valida_valor("depósito")
    
    if deposito == 0:
        return "\nOperação cancelada. Retornando ao menu...\n"
    
    saldo += deposito
    return f"Depósito realizado com sucesso. Agora, o seu saldo é {saldo:.2f}.\n"

# Função que realiza o saque   
def sacar():
    global saldo
    saque = recebe_e_valida_valor("saque")
    print()
    if saque == 0:
        return "\nOperação cancelada. Retornando ao menu...\n"
    if saque > saldo:
        return "\nVocê não possui este valor.\n"
    saldo -= saque
    return f"Saque realizado com sucesso. Agora, o seu saldo é {saldo:.2f}.\n"

# Função que consulta o saldo
def consultar_saldo():
    global saldo
    return f"Saldo atual: R${saldo:.2f}\n"



# Execução
if __name__ == "__main__":
    saldo = 200.00

    while True:
        menu()
        print("AVISO: Caso queira cancelar a operação de depósito ou saque, basta enviar um 0 (zero).\n")
        opcao = recebe_e_valida_opcao()
        
        if opcao == 1:
            print(depositar())
        if opcao == 2:
            if saldo == 0: 
                print("O seu saldo está zerado! Deposite algum valor primeiro.\n")
            else:
                print(sacar())
        if opcao == 3:
            print(consultar_saldo())
        if opcao == 4:
            break