from diagnostico_industrial import ArvoreDiagnosticoIndustrial

def teste_diagnostico():
    print("🔧 Assistente de Diagnóstico - Equipamentos Industriais")
    print("=" * 60)
    print("Este é um teste do sistema de diagnóstico industrial.")
    print("Primeiro escolha o problema, depois responda SIM ou NÃO.\n")
    
    diagnostico = ArvoreDiagnosticoIndustrial()
    mensagem_atual = diagnostico.iniciar_diagnostico()
    
    print(mensagem_atual)
    
    while True:
        resposta = input("\nSua resposta: ").strip()
        
        if resposta.lower() in ['sair', 'exit', 'quit']:
            print("👋 Encerrando teste...")
            break
        
        if resposta.lower() in ['reiniciar', 'restart']:
            diagnostico = ArvoreDiagnosticoIndustrial()
            mensagem_atual = diagnostico.iniciar_diagnostico()
            print(f"\n{mensagem_atual}")
            continue
        
        # Se ainda não selecionou o equipamento
        if not diagnostico.equipamento_selecionado:
            resposta_processada, continua = diagnostico.processar_selecao_menu(resposta)
            print(f"\n{resposta_processada}")
            if continua:
                mensagem_atual = resposta_processada
            continue
        
        # Processa resposta do diagnóstico
        resposta_processada, completo = diagnostico.processar_resposta(resposta)
        print(f"\n{resposta_processada}")
        
        if completo:
            print("\n" + "=" * 60)
            print("🎯 Diagnóstico concluído!")
            print("Digite 'reiniciar' para novo teste ou 'sair' para encerrar.")
            print("=" * 60)
        else:
            mensagem_atual = resposta_processada

def teste_cenarios_especificos():
    print("\n🧪 Teste de Cenários Específicos")
    print("=" * 60)
    
    cenarios = [
        {
            "nome": "Reset não funcionando - Botão de emergência travado",
            "respostas": ["1", "nao"]  # Reset, botão não solto
        },
        {
            "nome": "Reset não funcionando - Sensor magnético desalinhado", 
            "respostas": ["1", "sim", "nao"]  # Reset, botão solto, sensor não encostado
        },
        {
            "nome": "Reset não funcionando - Relé não energizado",
            "respostas": ["1", "sim", "sim", "nao"]  # Reset, botão solto, sensor OK, relé não energizado
        },
        {
            "nome": "Reset não funcionando - Todos OK (atendimento)",
            "respostas": ["1", "sim", "sim", "sim"]  # Reset, todos OK
        },
        {
            "nome": "Separadora não ligando - Chave alavanca com problema",
            "respostas": ["2", "nao"]  # Separadora, chave não funciona
        },
        {
            "nome": "Separadora não ligando - Problema no botão",
            "respostas": ["2", "sim", "sim", "sim"]  # Separadora, chave OK, cabos OK, botão OK
        },
        {
            "nome": "Separadora não ligando - Atendimento necessário",
            "respostas": ["2", "sim", "sim", "nao"]  # Separadora, chave OK, cabos OK, não liga
        },
        {
            "nome": "Moinho não ligando - Teste completo",
            "respostas": ["3", "sim", "sim", "sim"]  # Moinho, todos OK até botão
        }
    ]
    
    for i, cenario in enumerate(cenarios, 1):
        print(f"\n📋 Cenário {i}: {cenario['nome']}")
        print("-" * 50)
        
        diagnostico = ArvoreDiagnosticoIndustrial()
        mensagem = diagnostico.iniciar_diagnostico()
        
        for resposta in cenario['respostas']:
            if not diagnostico.equipamento_selecionado:
                mensagem, continua = diagnostico.processar_selecao_menu(resposta)
            else:
                mensagem, completo = diagnostico.processar_resposta(resposta)
                if completo:
                    break
        
        print(mensagem)
        print("\n" + "=" * 60)

def main():
    print("🤖 Teste do Assistente de Diagnóstico Industrial")
    print("Escolha uma opção:")
    print("1. Teste interativo")
    print("2. Teste de cenários específicos")
    print("3. Ambos")
    
    opcao = input("\nSua escolha (1-3): ").strip()
    
    if opcao == "1":
        teste_diagnostico()
    elif opcao == "2":
        teste_cenarios_especificos()
    elif opcao == "3":
        teste_cenarios_especificos()
        print("\n" + "=" * 60)
        teste_diagnostico()
    else:
        print("❌ Opção inválida")

if __name__ == "__main__":
    main()
