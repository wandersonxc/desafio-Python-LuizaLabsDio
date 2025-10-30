import textwrap

# Função para exibir o menu
def menu():
    """
    Exibe o menu principal e retorna a opção escolhida pelo usuário.
    """
    menu_texto = """\n
    ================ MENU ================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova conta
    [lc]\tListar contas
    [nu]\tNovo usuário
    [ar]\tGerar/Exibir relatório
    [q]\tSair
    => """
    return input(textwrap.dedent(menu_texto))

# Função para salvar dados no arquivo
def salvar_dados(usuarios, contas):
    """
    Salva os usuários e contas no arquivo 'banco_dados.txt'.
    """
    with open("banco_dados.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("=== RELATÓRIO DE CONTAS E USUÁRIOS ===\n\n")

        if not usuarios:
            arquivo.write("Nenhum usuário cadastrado.\n")
        else:
            arquivo.write("USUÁRIOS CADASTRADOS:\n")
            for u in usuarios:
                arquivo.write(f"- {u['nome']} | CPF: {u['cpf']} | Nasc.: {u['data_nascimento']}\n")
                arquivo.write(f"  Endereço: {u['endereco']}\n\n")

        if not contas:
            arquivo.write("Nenhuma conta cadastrada.\n")
        else:
            arquivo.write("CONTAS CADASTRADAS:\n")
            for c in contas:
                arquivo.write(
                    f"- Agência: {c['agencia']} | Conta: {c['numero_conta']} | Titular: {c['usuario']['nome']}\n"
                )

        arquivo.write("\n=== FIM DO RELATÓRIO ===\n")

# Função para exibir o conteúdo do arquivo
def exibir_arquivo():
    """
    Exibe o conteúdo do arquivo 'banco_dados.txt' no console.
    """
    try:
        with open("banco_dados.txt", "r", encoding="utf-8") as arquivo:
            print("\n================ ARQUIVO DE DADOS ================\n")
            print(arquivo.read())
            print("===================================================")
    except FileNotFoundError:
        print("\n@@@ Nenhum arquivo encontrado. Gere um relatório primeiro! @@@")

# Funções originais
def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito:\tR$ {valor:.2f}\n"
        print("\n=== Depósito realizado com sucesso! ===")
    else:
        print("\n@@@ Operação falhou! Valor inválido. @@@")
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("\n@@@ Operação falhou! Saldo insuficiente. @@@")
    elif excedeu_limite:
        print("\n@@@ Operação falhou! Valor excede o limite de saque. @@@")
    elif excedeu_saques:
        print("\n@@@ Operação falhou! Limite diário de saques atingido. @@@")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque:\t\tR$ {valor:.2f}\n"
        numero_saques += 1
        print("\n=== Saque realizado com sucesso! ===")
    else:
        print("\n@@@ Operação falhou! Valor inválido. @@@")

    return saldo, extrato

def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\t\tR$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente números): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe um usuário com esse CPF! @@@")
        return

    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    usuarios.append({
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf,
        "endereco": endereco
    })

    print("\n=== Usuário criado com sucesso! ===")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [u for u in usuarios if u["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n=== Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("\n@@@ Usuário não encontrado. Criação de conta encerrada. @@@")

def listar_contas(contas):
    if not contas:
        print("\n@@@ Nenhuma conta cadastrada. @@@")
        return

    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print("=" * 100)
        print(textwrap.dedent(linha))

# Função principal
def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "ar":
            salvar_dados(usuarios, contas)
            exibir_arquivo()

        elif opcao == "q":
            print("\n=== Obrigado por usar nosso sistema bancário! ===")
            break

        else:
            print("\n@@@ Operação inválida. Tente novamente. @@@")

# Início do programa
if __name__ == "__main__":
    main()