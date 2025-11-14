import csv

print("=== SISTEMA DE ORÇAMENTO MENSAL - IMOBILIÁRIA R.M ===")

while True:
    print("\nSelecione o tipo de imóvel:")
    print("1 - Apartamento  (R$700,00)")
    print("2 - Casa         (R$900,00)")
    print("3 - Estúdio      (R$1200,00)")

    opcao = int(input("Digite a opção (1-3): "))

    if opcao == 1:
        tipo = "Apartamento"
        valor = 700
    elif opcao == 2:
        tipo = "Casa"
        valor = 900
    elif opcao == 3:
        tipo = "Estúdio"
        valor = 1200
    else:
        print("Opção inválida.")
        continue

    if opcao in [1, 2]:
        while True:
            q = int(input("Quantidade de quartos (1 ou 2): "))
            if q == 1:
                break
            if q == 2:
                valor += 250
                break
            print("Valor inválido.")
    else:
        q = 1

    while True:
        g = input("Deseja garagem? (s/n): ").lower()
        if g == "s":
            if opcao == 3:
                while True:
                    vagas = int(input("Quantidade de vagas: "))
                    if vagas >= 1:
                        if vagas == 1 or vagas == 2:
                            valor += 250
                        else:
                            valor += 250 + (vagas - 2) * 60
                        break
                    print("Número inválido.")
            else:
                valor += 300
            break
        if g == "n":
            break
        print("Digite apenas s ou n.")

    while True:
        c = input("Possui crianças? (s/n): ").lower()
        if c == "s":
            break
        if c == "n":
            if tipo == "Apartamento":
                valor *= 0.95
            break
        print("Digite apenas s ou n.")

    print("\n=== ORÇAMENTO FINAL ===")
    print("Imóvel:", tipo)
    print("Quartos:", q)
    print("Valor mensal: R$", round(valor, 2))

    contrato = 2000
    while True:
        p = int(input("Parcelas do contrato (1 a 5): "))
        if 1 <= p <= 5:
            break
        print("Valor inválido.")

    v_parcela = contrato / p

    print("Contrato:", contrato)
    print("Parcelas:", p, "x de R$", round(v_parcela, 2))

    with open("orcamento.csv", "w", newline="", encoding="utf-8") as arq:
        w = csv.writer(arq)
        w.writerow(["Item", "Valor"])
        w.writerow(["Tipo", tipo])
        w.writerow(["Quartos", q])
        w.writerow(["Mensalidade", round(valor, 2)])
        w.writerow(["Contrato", contrato])
        w.writerow(["Parcelamento", f"{p}x de {round(v_parcela,2)}"])

    print("\nArquivo 'orcamento.csv' criado.")

    sair = input("Deseja gerar outro orçamento? (s/n): ").lower()
    if sair == "n":
        print("Sistema encerrado.")
        break