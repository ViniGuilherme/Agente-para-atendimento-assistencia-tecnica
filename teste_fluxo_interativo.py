from diagnostico_industrial import ArvoreDiagnosticoIndustrial

def teste_fluxo_interativo():
    print("🔧 Teste do Fluxo Interativo - Confirmação de Soluções")
    print("=" * 60)
    print("Este teste demonstra o novo fluxo onde o bot pergunta se a solução funcionou.")
    print("Se não funcionar, ele continua para os próximos passos.\n")
    
    # Cenário 1: Solução funcionou
    print("📋 CENÁRIO 1: Solução funcionou")
    print("-" * 40)
    
    diagnostico = ArvoreDiagnosticoIndustrial()
    mensagem = diagnostico.iniciar_diagnostico()
    print(f"Bot: {mensagem}")
    
    # Seleciona reset
    resposta, continua = diagnostico.processar_selecao_menu("1")
    print(f"Cliente: 1")
    print(f"Bot: {resposta}")
    
    # Botão não solto
    resposta, completo = diagnostico.processar_resposta("nao")
    print(f"Cliente: NÃO")
    print(f"Bot: {resposta}")
    
    # Solução não funcionou
    resposta, completo = diagnostico.processar_resposta("nao")
    print(f"Cliente: NÃO (não funcionou)")
    print(f"Bot: {resposta}")
    
    # Continua para próximo passo
    resposta, completo = diagnostico.processar_resposta("sim")
    print(f"Cliente: SIM")
    print(f"Bot: {resposta}")
    
    print("\n" + "=" * 60)
    
    # Cenário 2: Solução funcionou
    print("📋 CENÁRIO 2: Solução funcionou na primeira tentativa")
    print("-" * 40)
    
    diagnostico2 = ArvoreDiagnosticoIndustrial()
    mensagem = diagnostico2.iniciar_diagnostico()
    print(f"Bot: {mensagem}")
    
    # Seleciona separadora
    resposta, continua = diagnostico2.processar_selecao_menu("2")
    print(f"Cliente: 2")
    print(f"Bot: {resposta}")
    
    # Chave não funciona
    resposta, completo = diagnostico2.processar_resposta("nao")
    print(f"Cliente: NÃO")
    print(f"Bot: {resposta}")
    
    # Solução funcionou
    resposta, completo = diagnostico2.processar_resposta("sim")
    print(f"Cliente: SIM (funcionou)")
    print(f"Bot: {resposta}")
    
    print("\n" + "=" * 60)
    
    # Cenário 3: Fluxo completo até atendimento
    print("📋 CENÁRIO 3: Fluxo completo até atendimento")
    print("-" * 40)
    
    diagnostico3 = ArvoreDiagnosticoIndustrial()
    mensagem = diagnostico3.iniciar_diagnostico()
    print(f"Bot: {mensagem}")
    
    # Seleciona moinho
    resposta, continua = diagnostico3.processar_selecao_menu("3")
    print(f"Cliente: 3")
    print(f"Bot: {resposta}")
    
    # Chave funciona
    resposta, completo = diagnostico3.processar_resposta("sim")
    print(f"Cliente: SIM")
    print(f"Bot: {resposta}")
    
    # Cabos funcionam
    resposta, completo = diagnostico3.processar_resposta("sim")
    print(f"Cliente: SIM")
    print(f"Bot: {resposta}")
    
    # Teste direto não liga
    resposta, completo = diagnostico3.processar_resposta("nao")
    print(f"Cliente: NÃO")
    print(f"Bot: {resposta}")

def teste_interativo():
    print("\n🎮 TESTE INTERATIVO")
    print("=" * 60)
    print("Agora você pode testar o fluxo interativamente!")
    print("O bot irá perguntar se as soluções funcionaram.\n")
    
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

def main():
    print("🤖 Teste do Novo Fluxo Interativo")
    print("Escolha uma opção:")
    print("1. Demonstração automática dos cenários")
    print("2. Teste interativo")
    print("3. Ambos")
    
    opcao = input("\nSua escolha (1-3): ").strip()
    
    if opcao == "1":
        teste_fluxo_interativo()
    elif opcao == "2":
        teste_interativo()
    elif opcao == "3":
        teste_fluxo_interativo()
        teste_interativo()
    else:
        print("❌ Opção inválida")

if __name__ == "__main__":
    main()
