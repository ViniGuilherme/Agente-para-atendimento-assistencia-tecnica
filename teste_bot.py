"""
Script de teste para o assistente de diagnóstico
Permite testar a funcionalidade sem WhatsApp
"""
from diagnostico_arvore import ArvoreDiagnostico

def teste_diagnostico():
    """Testa o sistema de diagnóstico interativamente"""
    print("🔧 Assistente de Diagnóstico - Notebook")
    print("=" * 50)
    print("Este é um teste do sistema de diagnóstico.")
    print("Responda SIM ou NÃO para as perguntas.\n")
    
    diagnostico = ArvoreDiagnostico()
    mensagem_atual = diagnostico.iniciar_diagnostico()
    
    print(mensagem_atual)
    
    while True:
        resposta = input("\nSua resposta: ").strip()
        
        if resposta.lower() in ['sair', 'exit', 'quit']:
            print("👋 Encerrando teste...")
            break
        
        if resposta.lower() in ['reiniciar', 'restart']:
            diagnostico = ArvoreDiagnostico()
            mensagem_atual = diagnostico.iniciar_diagnostico()
            print(f"\n{mensagem_atual}")
            continue
        
        resposta_processada, completo = diagnostico.processar_resposta(resposta)
        print(f"\n{resposta_processada}")
        
        if completo:
            print("\n" + "=" * 50)
            print("🎯 Diagnóstico concluído!")
            print("Digite 'reiniciar' para novo teste ou 'sair' para encerrar.")
            print("=" * 50)

def teste_cenarios_especificos():
    """Testa cenários específicos de diagnóstico"""
    print("\n🧪 Teste de Cenários Específicos")
    print("=" * 50)
    
    cenarios = [
        {
            "nome": "Notebook não liga - Problema na tomada",
            "respostas": ["sim", "nao", "nao"]  # Não liga, sem LED, não testou tomada
        },
        {
            "nome": "Notebook não liga - Carregador defeituoso", 
            "respostas": ["sim", "nao", "sim", "nao"]  # Não liga, sem LED, testou tomada, não carrega
        },
        {
            "nome": "Notebook liga mas trava",
            "respostas": ["nao", "sim"]  # Liga, mas trava
        },
        {
            "nome": "Problema de tela",
            "respostas": ["nao", "nao", "sim"]  # Liga, não trava, tela preta mas com som
        }
    ]
    
    for i, cenario in enumerate(cenarios, 1):
        print(f"\n📋 Cenário {i}: {cenario['nome']}")
        print("-" * 40)
        
        diagnostico = ArvoreDiagnostico()
        mensagem = diagnostico.iniciar_diagnostico()
        
        for resposta in cenario['respostas']:
            mensagem, completo = diagnostico.processar_resposta(resposta)
            if completo:
                break
        
        print(mensagem)
        print("\n" + "=" * 50)

def main():
    """Função principal do teste"""
    print("🤖 Teste do Assistente de Diagnóstico")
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
        print("\n" + "=" * 50)
        teste_diagnostico()
    else:
        print("❌ Opção inválida")

if __name__ == "__main__":
    main()
