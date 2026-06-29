#=========================================================
# Sistema de Vendas de Madeira
# Autora: Jakline da Silva Machado
# Descrição: Sistema de Vendas de Madeira com cálculo de
# desconto por quantidade e frete
#=========================================================

print("Bem vindo ao Sistema de Vendas de Madeira da Jakline da Silva Machado")


print("-"*70)
print("=== SISTEMA DE VENDAS MADEIREIRA MACHADO ===")
print("-"*70)

#==========================================================================
        # Dicionário dos Tipos de Madeira e valor por metro cúbico
#==========================================================================
# Chave: código da madeira (3 letras) | Valor: nome completo e preço por m³
madeiras = {
    "PIN" : {"nome" : "Tora de Pinho", "preco": 150.40},
    "PER" : {"nome" : "Tora de Peroba", "preco": 170.20},
    "MOG" : {"nome" : "Tora de Mogno", "preco": 190.90},
    "IPE" : {"nome" : "Tora de Ipê", "preco": 210.10},
    "IMB" : {"nome" : "Tora de Imbuia", "preco": 220.70}

}
#====================================================================
#       Mostra as opções de madeiras disponíveis para o cliente
#====================================================================

# Itera sobre o dicionário, exibindo código, nome e preço.
print("\n--- TIPOS DE MADEIRA DISPONÍVEIS ---\n")
for tipo, info in madeiras.items():
    print(f"{tipo} - {info['nome']} - R$ {info['preco']:.2f}/m³")

#=============================================================================
#                          Escolha da Madeira
#=============================================================================
# Loop infinito que só é interrompido quando o usuário digita um código válido
while True:
    tipoMadeira = input("\nEscolha o tipo de madeira desejado: ").upper()

    # Verifica se o código digitado existe no dicionário de madeiras
    if tipoMadeira in madeiras:
        break # sai do loop se der certo
    else:
        print("Opção inválida. Escolha entre PIN, PER, MOG, IPE, IMB")

#=======================================================================
# Função que retorna a mensagem com o tipo de madeira escolhido
# Baseada na variável global tipoMadeira
#=======================================================================

def escolha_tipo():

    # Estrutura condicional para identificar qual madeira foi selecionada
    if tipoMadeira == "PIN":
        return "Você escolheu Tora de Pinho"
    elif tipoMadeira == "PER":
        return "Você escolheu Tora de Peroba"
    elif tipoMadeira == "MOG":
        return "Você escolheu Tora de Mogno"
    elif tipoMadeira == "IPE":
        return "Você escolheu Tora de Ipe"
    elif tipoMadeira == "IMB":
        return "Você escolheu Tora de Imb"
    else:
        return "Opção inválida."

#=======================================================================
# Chamando a função para obter a mensagem e exibindo o preço
#=======================================================================
resultado = escolha_tipo()
print(resultado)
print(f"Preço: R$ {madeiras[tipoMadeira]['preco']:.2f}/m³")

# Variável para armazenar a quantidade de toras em metros cúbicos
quantidade_toras = 0.0

#===========================================================================================
# Função que calcula o percentual de desconto baseado na quantidade
# Regras: <100m³ = 0% | <500m³ = 4% | <1000m³ = 9% | ≤2000m³ = 16% | >2000m³ = -1 (inválido)
#===========================================================================================
def qtd_toras():
    # Verifica a faixa de quantidade e retorna o percentual de desconto correspondente
    if quantidade_toras < 100:
        return 0    # 0% de desconto
    elif quantidade_toras < 500:
        return 4    # 4 % de desconto
    elif quantidade_toras < 1000:
        return 9    # 9% de desconto
    elif  quantidade_toras <= 2000:
        return 16    # 16% de desconto
    else:
        return -1   # Quantidade acima do permitido


# Variável para armazenar o percentual de desconto que será aplicado
desconto = 0
#=======================================================================
# Entrada da Quantidade de Toras com validação
# Loop até que o usuário informe uma quantidade válida (entre 0 e 2000)
#=======================================================================
while True:
    try:
        # Solicita a quantidade de toras em metros cúbicos
        quantidade_toras = float(input("Digite a quantidade de toras (m³) [máx 2000]: ? "))

        # Valida se a quantidade é maior que zero
        if quantidade_toras <= 0:
            print("A quantidade de toras deve ser maior que zero!")
            continue

        # Chama a função para calcular o desconto baseado na quantidade informada
        desconto = qtd_toras()

        # Verifica se a quantidade excede o limite máximo de 2000m³
        if desconto == -1:
            print("Quantidade acima de 2000m³ não é aceita!")
            print("Por favor, digite um valor até 2000m³")
        else:
            break # Quantidade válida, sai do loop

    except ValueError:
        # Tratamento de erro para quando o usuário digita texto ao invés de números
        print("Digite apenas números (use pontos para casas decimais. Por exemplo: 190.9)")

#=======================================================================
# Função para escolha do tipo de transporte
# Apresenta as opções e retorna o nome e valor do transporte escolhido
#=======================================================================
def transporte():

    # Exibe o menu de opções de transporte com seus respectivos valores
    print("\nOpções de Transporte")
    print("1 - Transporte Rodoviário - R$1000")
    print("2 - Transporte Ferroviário - R$2000")
    print("3 - Transporte Hidroviário - R$3000")

    # Loop até que o usuário escolha uma opção válida
    while True:
        try:
            opcao = int(input("\nEscolha o tipo de transporte (1, 2 ou 3): "))

            # Retorna o nome e valor conforme a opção selecionada
            if opcao == 1:
                return "Transporte Rodoviário", 1000.00
            elif opcao == 2:
                return "Transporte Ferroviário", 2000.00
            elif opcao == 3:
                return "Transporte Hidroviário", 3000.00
            else:
                print("Opção inválida! Digite 1, 2 ou 3.")

        except ValueError:
            # Tratamento de erro para entrada não numérica
            print("Digite apenas números (1, 2 ou 3)")

# Chama a função e armazena os valores retornados
tipo_transporte, custo_transporte = transporte()

#======================================================
# Cálculo do Total a Pagar
# Etapas do cálculo:
# 1. Valor bruto = preço unitário × quantidade
# 2. Desconto = valor bruto × (percentual / 100)
# 3. Valor da madeira com desconto = valor bruto - desconto
# 4. Total final = valor da madeira com desconto + custo do transporte
#======================================================

preco_unitario = madeiras[tipoMadeira]['preco'] # Obtém o preço por m³ da madeira escolhida
valor_bruto = preco_unitario * quantidade_toras # Calcula o valor total sem desconto
valor_desconto = valor_bruto * (desconto / 100) # Calcula o valor do desconto aplicado
valor_madeira_desconto = valor_bruto - valor_desconto # Subtrai o desconto do valor bruto
total_a_pagar = valor_madeira_desconto + custo_transporte # Soma o valor da madeira com o frete

#======================================================


#======================================================
# Exibe o resultado com o total a pagar
# Mostra todos os detalhes da venda para o cliente
#======================================================
print("\n" + "-"*70)
print("RESUMO FINAL DA VENDA")
print("-"*70)
print(f"Madeira: {resultado}")      # Exibe o tipo de madeira escolhido
print(f"Quantidade de toras: {quantidade_toras:.2f} m³")         # Exibe a quantidade em m³
print(f"Preço unitário: R$ {preco_unitario:.2f}")       # Exibe o preço por m³
print(f"Valor bruto: R$ {valor_bruto:.2f}")     # Exibe o valor total sem desconto
print(f"Desconto: R$ {desconto:.2f}")       # Exibe o percentual de desconto aplicado
print(f"Valor do desconto: R$ {valor_desconto:.2f}")        # Exibe o valor monetário do desconto
print(f"Valor com desconto: R$ {valor_madeira_desconto:.2f}")        #Exibe o valor após aplicar o desconto
print(f"Transporte: {tipo_transporte} - {custo_transporte:.2f}")        # Exibe o tipo de transporte e seu valor
print("-"*70)
print(f"TOTAL A PAGAR: {total_a_pagar:.2f}")        ## Exibe o valor final a ser pago
print("-"*70)




