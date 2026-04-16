# =============================================================================
# SISTEMA DE GERENCIAMENTO - UNICESUMAR PARKING
# Disciplinas: Aplicativos Computacionais e Algoritmos e Programação Estruturada
# =============================================================================
# Este programa gerencia um estacionamento comercial com as seguintes funções:
#   - Registrar entrada e saída de veículos
#   - Calcular o valor da cobrança por permanência
#   - Exibir relatórios por tipo de veículo
#   - Mostrar total arrecadado e veículos isentos
# =============================================================================

# -------------------------
# IMPORTAÇÃO DE BIBLIOTECAS
# -------------------------
from datetime import datetime  # Para capturar data e hora de entrada/saída


# -----------------------------------------------------------------------
# VARIÁVEIS GLOBAIS
# Armazenam os dados do estacionamento durante a execução do programa
# -----------------------------------------------------------------------

# Dicionário principal: chave = placa do veículo, valor = dicionário com dados
veiculos_estacionados = {}

# Contadores por tipo de veículo (veículos que SAÍRAM e foram cobrados/isentos)
contador_motocicleta = 0
contador_carro = 0
contador_camionete = 0

# Total de dinheiro arrecadado no dia
total_arrecadado = 0.0

# Contador de veículos isentos (ficaram até 15 minutos)
total_isentos = 0


# =============================================================================
# FUNÇÕES DO SISTEMA
# =============================================================================

def calcular_cobranca(minutos):
    """
    Calcula o valor a ser cobrado com base no tempo de permanência em minutos.

    Critérios de cobrança:
      - Até 15 minutos: isento (R$ 0,00)
      - De 16 a 60 minutos: R$ 1,50
      - Após 60 minutos: R$ 1,50 + R$ 1,00 por hora adicional iniciada

    Parâmetros:
        minutos (int): tempo total de permanência em minutos

    Retorna:
        float: valor a ser cobrado
    """
    if minutos <= 15:
        # Isento de pagamento
        return 0.0
    elif minutos <= 60:
        # Taxa fixa de R$ 1,50 para até 60 minutos
        return 1.50
    else:
        # R$ 1,50 pela primeira hora + R$ 1,00 por hora adicional iniciada
        horas_extras = (minutos - 60)  # minutos além dos primeiros 60
        # Cada hora extra iniciada conta como 1 hora (arredondamos para cima)
        import math
        horas_adicionais = math.ceil(horas_extras / 60)
        return 1.50 + (horas_adicionais * 1.00)


def registrar_entrada():
    """
    Registra a entrada de um novo veículo no estacionamento.
    Solicita ao usuário a placa e o tipo do veículo.
    """
    print("\n--- REGISTRAR ENTRADA ---")

    # Solicita e valida a placa do veículo
    placa = input("Digite a placa do veículo: ").strip().upper()

    # Verifica se o veículo já está estacionado
    if placa in veiculos_estacionados:
        print(f"⚠ Veículo com placa {placa} já está estacionado!")
        return

    # Solicita e valida o tipo de veículo
    print("Tipos de veículos aceitos:")
    print("  1 - Motocicleta")
    print("  2 - Carro de passeio")
    print("  3 - Camionete")
    tipo_opcao = input("Escolha o tipo (1, 2 ou 3): ").strip()

    # Mapeia a opção para o nome do tipo
    tipos = {"1": "motocicleta", "2": "carro", "3": "camionete"}

    if tipo_opcao not in tipos:
        print("⚠ Tipo de veículo inválido! Tente novamente.")
        return

    tipo = tipos[tipo_opcao]

    # Registra a hora de entrada como o momento atual
    hora_entrada = datetime.now()

    # Armazena os dados do veículo no dicionário
    veiculos_estacionados[placa] = {
        "tipo": tipo,
        "hora_entrada": hora_entrada
    }

    print(f"\n✓ Veículo registrado com sucesso!")
    print(f"  Placa     : {placa}")
    print(f"  Tipo      : {tipo.capitalize()}")
    print(f"  Entrada   : {hora_entrada.strftime('%H:%M')}")


def registrar_saida():
    """
    Registra a saída de um veículo, calcula o tempo de permanência
    e o valor a ser cobrado. Atualiza os contadores e o total arrecadado.
    """
    global total_arrecadado, total_isentos
    global contador_motocicleta, contador_carro, contador_camionete

    print("\n--- REGISTRAR SAÍDA ---")

    # Verifica se há veículos estacionados
    if not veiculos_estacionados:
        print("⚠ Não há veículos estacionados no momento.")
        return

    placa = input("Digite a placa do veículo: ").strip().upper()

    # Verifica se o veículo está estacionado
    if placa not in veiculos_estacionados:
        print(f"⚠ Veículo com placa {placa} não encontrado no estacionamento.")
        return

    # Obtém os dados do veículo
    dados = veiculos_estacionados[placa]
    hora_entrada = dados["hora_entrada"]
    tipo = dados["tipo"]

    # Registra a hora de saída
    hora_saida = datetime.now()

    # Calcula o tempo de permanência em minutos
    diferenca = hora_saida - hora_entrada
    minutos_total = int(diferenca.total_seconds() / 60)

    # Calcula o valor da cobrança
    valor = calcular_cobranca(minutos_total)

    # Atualiza o total arrecadado
    total_arrecadado += valor

    # Atualiza o contador de isentos
    if valor == 0.0:
        total_isentos += 1

    # Atualiza o contador do tipo de veículo correspondente
    if tipo == "motocicleta":
        contador_motocicleta += 1
    elif tipo == "carro":
        contador_carro += 1
    elif tipo == "camionete":
        contador_camionete += 1

    # Remove o veículo do dicionário de estacionados
    del veiculos_estacionados[placa]

    # Exibe o resumo da saída
    print(f"\n✓ Saída registrada com sucesso!")
    print(f"  Placa        : {placa}")
    print(f"  Tipo         : {tipo.capitalize()}")
    print(f"  Entrada      : {hora_entrada.strftime('%H:%M')}")
    print(f"  Saída        : {hora_saida.strftime('%H:%M')}")
    print(f"  Permanência  : {minutos_total} minuto(s)")
    if valor == 0.0:
        print(f"  Valor        : ISENTO")
    else:
        print(f"  Valor        : R$ {valor:.2f}")


def exibir_veiculos_estacionados():
    """
    Exibe a lista de todos os veículos atualmente no estacionamento,
    agrupados por tipo, com hora de entrada.
    """
    print("\n--- VEÍCULOS ESTACIONADOS ---")

    if not veiculos_estacionados:
        print("Nenhum veículo estacionado no momento.")
        return

    # Contadores por tipo para os veículos atualmente no pátio
    count_moto = 0
    count_carro = 0
    count_camionete = 0

    print(f"\n{'PLACA':<12} {'TIPO':<15} {'ENTRADA':<10}")
    print("-" * 40)

    for placa, dados in veiculos_estacionados.items():
        tipo = dados["tipo"]
        entrada = dados["hora_entrada"].strftime("%H:%M")
        print(f"{placa:<12} {tipo.capitalize():<15} {entrada:<10}")

        # Contabiliza por tipo
        if tipo == "motocicleta":
            count_moto += 1
        elif tipo == "carro":
            count_carro += 1
        elif tipo == "camionete":
            count_camionete += 1

    print("-" * 40)
    print(f"\nResumo atual no pátio:")
    print(f"  Motocicletas    : {count_moto}")
    print(f"  Carros de passeio: {count_carro}")
    print(f"  Camionetes      : {count_camionete}")
    print(f"  Total           : {len(veiculos_estacionados)}")


def exibir_relatorio():
    """
    Exibe o relatório geral do dia com:
      - Quantidade de veículos atendidos por tipo (que já saíram)
      - Total arrecadado até o momento
      - Quantidade de veículos isentos
    """
    print("\n--- RELATÓRIO DO DIA ---")

    # Total de veículos que já passaram pelo estacionamento (saíram)
    total_saidas = contador_motocicleta + contador_carro + contador_camionete

    print(f"\nVeículos atendidos (já saíram):")
    print(f"  Motocicletas     : {contador_motocicleta}")
    print(f"  Carros de passeio: {contador_carro}")
    print(f"  Camionetes       : {contador_camionete}")
    print(f"  Total saídas     : {total_saidas}")
    print(f"\nVeículos ainda no pátio: {len(veiculos_estacionados)}")
    print(f"\nTotal arrecadado: R$ {total_arrecadado:.2f}")
    print(f"Veículos isentos : {total_isentos}")


def exibir_menu():
    """
    Exibe o menu principal do sistema com todas as opções disponíveis.
    """
    print("\n" + "=" * 45)
    print("     UNICESUMAR PARKING - SISTEMA DE GESTÃO")
    print("=" * 45)
    print("  1 - Registrar entrada de veículo")
    print("  2 - Registrar saída de veículo")
    print("  3 - Ver veículos estacionados")
    print("  4 - Ver relatório do dia")
    print("  0 - Encerrar sistema")
    print("=" * 45)


# =============================================================================
# PROGRAMA PRINCIPAL
# Loop principal que mantém o sistema rodando até o operador encerrar
# =============================================================================

def main():
    """
    Função principal do programa. Controla o fluxo com um menu interativo.
    """
    print("\nBem-vindo ao sistema UniCesumar Parking!")
    print("Horário de funcionamento: 8h00 às 18h00 (seg a sáb)")

    # Loop principal do sistema
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            # Registrar entrada
            registrar_entrada()

        elif opcao == "2":
            # Registrar saída
            registrar_saida()

        elif opcao == "3":
            # Exibir veículos no pátio
            exibir_veiculos_estacionados()

        elif opcao == "4":
            # Exibir relatório do dia
            exibir_relatorio()

        elif opcao == "0":
            # Encerrar o sistema
            print("\n--- ENCERRANDO O SISTEMA ---")
            print("Todos os veículos foram retirados do estacionamento.")
            exibir_relatorio()
            print("\nAté logo! Sistema encerrado.")
            break

        else:
            # Opção inválida
            print("⚠ Opção inválida! Digite um número entre 0 e 4.")


# Ponto de entrada do programa
if __name__ == "__main__":
    main()
