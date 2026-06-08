def exibir_descricao_projeto():
    print("\n" + "=" * 75)
    print("O T.A.P.S. realiza a triagem preditiva de tanques aeroespaciais pós-pouso.")
    print("Coleta dados de telemetria acústica e isola estresses acima de 340 kHz.")
    print("Processa funções matemáticas para calcular o tamanho interno de trincas.")
    print("Aponta a região afetada, eliminando semanas de varredura manual cega.")
    print("Emite laudos de segurança Go/No-Go para liberação de novo abastecimento.")
    print("=" * 75)

def registrar_telemetria(lista_central):
    print("\n" + "─" * 60)
    print("          2 - REGISTRO DE TELEMETRIA OPERACIONAL")
    print("─" * 60)
    
    regiao_texto = ""
    while True:
        print("\nSelecione a Região do Tanque Monitorada:")
        print(" 1 - BASE DO TANQUE")
        print(" 2 - CORPO CENTRAL")
        print(" 3 - TOPO DO TANQUE")
        
        opcao_regiao = input("Digite a opção desejada (1, 2 ou 3): ")
        if opcao_regiao == "1":
            regiao_texto = "BASE DO TANQUE"
            break
        elif opcao_regiao == "2":
            regiao_texto = "CORPO CENTRAL"
            break
        elif opcao_regiao == "3":
            regiao_texto = "TOPO DO TANQUE"
            break
        else:
            print("\nOpção inválida! Digite apenas 1, 2 ou 3 para selecionar o local.")

    while True:
        leitura_bruta = int(input(" -> Digite a leitura analógica bruta do sensor (Faixa: 0 a 1023): "))
        
        if leitura_bruta >= 0 and leitura_bruta <= 1023:
            break 
        else:
            print("\nValor inválido! Digite um valor de 0 a 1023.")
            print("Por favor, tente novamente.")

    print('\n=== REVISÃO DOS DADOS DE ENTRADA ===')
    print(f' Região Técnica   : {regiao_texto}')
    print(f' Leitura          : {leitura_bruta}')
    
    confirmacao = input("\nConfirmar e salvar registro no banco de dados? (sim/nao): ")
    if confirmacao == "sim" or confirmacao == "s" or confirmacao == "SIM" or confirmacao == "S" or confirmacao == "Sim":
        novo_registro = [regiao_texto, leitura_bruta]
        lista_central.append(novo_registro)
        print("\nTelemetria consolidada com sucesso!")
    else:
        print("\nOperação cancelada. Os dados foram descartados.")
        
    return lista_central


def filtrar_anomalias(registros):
    lista_anomalias = []
    for dados in registros:
        valor_sensor = dados[1]
        if valor_sensor > 341:
            lista_anomalias.append(dados)
    return lista_anomalias


def exibir_relatorio_anomalias(lista_central):
    print("\n" + "─" * 60)
    print("          3 - FILTRAGEM AUTOMATIZADA DE ANOMALIAS")
    print("─" * 60)
    
    if len(lista_central) == 0:
        print("\nBanco de dados sem registros. Utilize a Opção 2 para alimentar o sistema.")
        return

    anomalias_detectadas = filtrar_anomalias(lista_central)
    
    print(f"\nTotal de registros avaliados : {len(lista_central)}")
    print(f"Focos de estresse detectados : {len(anomalias_detectadas)}")
    print("-" * 60)
    
    if len(anomalias_detectadas) > 0:
        print("COORDENADAS QUE EXIGEM VARREDURA:")
        
        i = 1
        for dados in anomalias_detectadas:
            regiao_atual = dados[0]
            valor_bruto = dados[1]
            print(f"  [{i}] Região: {regiao_atual} | Leitura: {valor_bruto}")
            i = i + 1
    else:
        print("\n[ GO ] Nenhuma anomalia detectada. Todas as regiões operam na faixa normal.")


def calcular_profundidade_trinca(valor_sensor):
    frequencia_khz = 300 + (valor_sensor * (600 - 300) / 1023)
    profundidade_mm = (0.00001 * (frequencia_khz ** 2)) + 0.1
    return profundidade_mm


def executar_calculo_preditivo(lista_central):
    print("\n" + "─" * 60)
    print("           4 - CÁLCULO PREDITIVO DE PROFUNDIDADE")
    print("─" * 60)
    
    if len(lista_central) == 0:
        print("\nNenhum dado armazenado para conversão. Acesse a Opção 2.")
        return
        
    print("\nSelecione um registro estrutural para a extração do laudo milimétrico:")
    
    posicao = 1
    for dados in lista_central:
        regiao_atual = dados[0]
        freq_atual = dados[1]
        print(f" [ {posicao} ] Região: {regiao_atual} | Leitura: {freq_atual}")
        posicao = posicao + 1
        
    while True:
        escolha = int(input("\nDigite o número correspondente ao registro: "))
        if escolha >= 1 and escolha <= len(lista_central):
            registro_selecionado = lista_central[escolha - 1]
            break
        else:
            print(f"Escolha inválida. Insira um índice entre 1 e {len(lista_central)}.")

    regiao_alvo = registro_selecionado[0]
    valor_alvo = registro_selecionado[1]
    
    tamanho_mm = calcular_profundidade_trinca(valor_alvo)
    frequencia_equivalente = 300 + (valor_alvo * (600 - 300) / 1023)
    
    print("\n" + "═" * 60)
    print("         STRATUM ENG. - LAUDO DE INSPEÇÃO TÉCNICA")
    print("═" * 60)
    print(f" Região Analisada   : {regiao_alvo}")
    print(f" Leitura            : {valor_alvo}")
    print(f" Frequência Mapeada : {frequencia_equivalente:.1f} kHz")
    print(f" Profundidade Real  : {tamanho_mm:.4f} mm")
    print("-" * 60)
    print(" Análise: Conversão de sinais e comportamento quadrático.")
    print("═" * 60)


def classificar_risco_veiculo(registros):
    if len(registros) == 0:
        return "INDEFINIDO"
        
    maior_leitura = 0
    for dados in registros:
        valor_atual = dados[1] 
        if valor_atual > maior_leitura:
            maior_leitura = valor_atual
            
    if maior_leitura <= 341:
        return "SEGURO"
    elif maior_leitura <= 682:
        return "MODERADO"
    else:
        return "CRÍTICO"


def exibir_painel_indicadores(lista_central):
    print("\n" + "─" * 60)
    print("       5 - PAINEL GERENCIAL DE INDICADORES")
    print("─" * 60)
    
    if len(lista_central) == 0:
        print("\nFalta de dados. Execute o registro de telemetria.")
        return
        
    status_final = classificar_risco_veiculo(lista_central)
    anomalias = filtrar_anomalias(lista_central)
    total_pontos = len(lista_central)
    
    print("\n" + "═" * 65)
    print("           STRATUM ENGINEERING - PROTOCOLO GO / NO-GO")
    print("═" * 65)
    print(f" Regiões Estruturais Mapeadas : {total_pontos}")
    print(f" Focos fora do Padrão Normal  : {len(anomalias)}")
    print("-" * 65)
    
    match status_final:
        case "SEGURO":
            print(" DIAGNÓSTICO: [ GO ] - ESTRUTURA OK")
            print(" AÇÃO EM SOLO: VEÍCULO LIBERADO PARA ABASTECIMENTO E PRÓXIMO VOO.")
        case "MODERADO":
            print(" DIAGNÓSTICO: [ NO-GO ] - ESTRUTURA EM ATENÇÃO")
            print(" AÇÃO EM SOLO: ABASTECIMENTO RETIDO. Realizar varredura.")
        case "CRÍTICO":
            print(" DIAGNÓSTICO: [ NO-GO ] - MICROFISSURA DETECTADA")
            print(" AÇÃO EM SOLO: OPERAÇÃO SUSPENSA. Direcionar ultrassom manual imediato.")
        case _:
            print(" DIAGNÓSTICO: STATUS INDEFINIDO")
            print(" AÇÃO EM SOLO: Telemetria insuficiente. Repita o escaneamento.")
    print("═" * 65)

banco_telemetria = []

while True:
    print('\n' + '═' * 60)
    print('     SISTEMA T.A.P.S. - TANK ACOUSTIC PREDICTIVE SYSTEM')
    print('═' * 60)
    print(' 1 - Apresentar Descrição do Projeto')
    print(' 2 - Registrar Telemetria de Voo')
    print(' 3 - Filtrar Anomalias Estruturais')
    print(' 4 - Executar Cálculo Preditivo de Dano')
    print(' 5 - Painel de Indicadores de Risco')
    print(' 6 - Encerrar Sistema')
    print('═' * 60)
    
    opcao = input("Selecione uma opção operacional (1-6): ")
    match opcao:
        case '1':
            exibir_descricao_projeto()
        case '2':
            banco_telemetria = registrar_telemetria(banco_telemetria)
        case '3':
            exibir_relatorio_anomalias(banco_telemetria)
        case '4':
            executar_calculo_preditivo(banco_telemetria)
        case '5':
            exibir_painel_indicadores(banco_telemetria)
        case '6':
            print("\nEncerrando o sistema. Obrigado por utilizar o T.A.P.S. - Stratum Engineering.")
            break
        case _:
            print("\nComando inválido! Digite um número inteiro de 1 a 6.")