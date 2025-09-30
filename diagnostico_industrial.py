from typing import Dict, List, Optional, Tuple

class NoDiagnosticoIndustrial:
    def __init__(self, pergunta: str, solucao_sim: Optional[str] = None, 
                 solucao_nao: Optional[str] = None, proximo_sim: Optional['NoDiagnosticoIndustrial'] = None,
                 proximo_nao: Optional['NoDiagnosticoIndustrial'] = None, 
                 tipo_equipamento: Optional[str] = None, proximo_nao_funcionou: Optional['NoDiagnosticoIndustrial'] = None):
        self.pergunta = pergunta
        self.solucao_sim = solucao_sim
        self.solucao_nao = solucao_nao
        self.proximo_sim = proximo_sim
        self.proximo_nao = proximo_nao
        self.proximo_nao_funcionou = proximo_nao_funcionou
        self.tipo_equipamento = tipo_equipamento

class ArvoreDiagnosticoIndustrial:
    def __init__(self):
        self.menu_principal = self._criar_menu_principal()
        self.diagnosticos = self._construir_diagnosticos()
        self.historico = []
        self.equipamento_selecionado = None
        self.aguardando_confirmacao_solucao = False
        self.no_solucao_atual = None
        
    def _criar_menu_principal(self) -> Dict[str, str]:
        return {
            "1": "Reset não funcionando",
            "2": "Separadora não ligando", 
            "3": "Moinho não ligando",
            "4": "Triturador não ligando",
            "5": "Acessório não funcionando",
            "6": "Falha de sobrecorrente"
        }
    
    def _construir_diagnosticos(self) -> Dict[str, NoDiagnosticoIndustrial]:
        reset_atendimento = NoDiagnosticoIndustrial(
            "Atendimento humano necessário",
            solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                       "✅ *Diagnóstico Completo - Reset*\n" +
                       "• Botão de emergência: SOLTO ✓\n" +
                       "• Sensor magnético: ENCOSTADO ✓\n" +
                       "• Relé de segurança: ENERGIZADO ✓\n\n" +
                       "🔧 *Problema identificado:* Todos os componentes estão OK\n" +
                       "📞 Um técnico especializado entrará em contato em breve.\n" +
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        )
        
        reset_rele = NoDiagnosticoIndustrial(
            "O relé de segurança está energizado?",
            proximo_sim=reset_atendimento,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Relé de segurança",
                solucao_nao="🔌 *Solução: Relé de Segurança*\n\n" +
                           "• Verifique se o relé de segurança está energizado\n" +
                           "• Confirme a alimentação elétrica do relé\n" +
                           "• Teste com multímetro se necessário\n" +
                           "• Se não energizar, pode ser problema na fonte de alimentação"
            )
        )
        
        reset_sensor = NoDiagnosticoIndustrial(
            "O sensor magnético está encostado um no outro?",
            proximo_sim=reset_rele,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Sensor magnético",
                solucao_nao="🧲 *Solução: Sensor Magnético*\n\n" +
                           "• Verifique se os sensores magnéticos estão alinhados\n" +
                           "• Confirme se há proximidade adequada entre eles\n" +
                           "• Limpe qualquer sujeira que possa interferir\n" +
                           "• Teste a continuidade dos cabos do sensor"
            )
        )
        
        reset_botao_proximo = NoDiagnosticoIndustrial(
            "Verifique se o sensor magnético está encostado um no outro?",
            proximo_sim=NoDiagnosticoIndustrial(
                "Verifique se o relé de segurança está energizado?",
                proximo_sim=NoDiagnosticoIndustrial(
                    "Atendimento humano necessário",
                    solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                               "✅ *Diagnóstico Completo - Reset*\n" +
                               "• Botão de emergência: LIBERADO ✓\n" +
                               "• Sensor magnético: ENCOSTADO ✓\n" +
                               "• Relé de segurança: ENERGIZADO ✓\n\n" +
                               "🔧 *Problema identificado:* Todos os componentes estão OK\n" +
                               "📞 Um técnico especializado entrará em contato em breve.\n" +
                               "⏰ Tempo médio de resposta: 5-15 minutos"
                ),
                proximo_nao=NoDiagnosticoIndustrial(
                    "Solução - Relé de segurança",
                    solucao_nao="🔌 *VERIFICAR RELÉ DE SEGURANÇA*\n\n" +
                               "1️⃣ Localize o relé de segurança (caixa pequena)\n" +
                               "2️⃣ Verifique se há LED verde aceso\n" +
                               "3️⃣ Se não acender: confira alimentação 24V\n" +
                               "4️⃣ Teste: desligue e ligue a chave geral\n" +
                               "5️⃣ Se não funcionar: problema na fonte\n\n" +
                               "✅ *Teste agora e me diga se funcionou*"
                )
            ),
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Sensor magnético",
                solucao_nao="🧲 *AJUSTAR SENSORES MAGNÉTICOS*\n\n" +
                           "1️⃣ Localize os dois sensores magnéticos\n" +
                           "2️⃣ Mova um sensor até ENCOSTAR no outro\n" +
                           "3️⃣ Deve ficar com GAP de máximo 2mm entre eles\n" +
                           "4️⃣ Limpe qualquer sujeira ou ferrugem\n" +
                           "5️⃣ Teste: separe e aproxime - deve 'clicar'\n\n" +
                           "✅ *Teste agora e me diga se funcionou*"
            )
        )
        
        reset_botao = NoDiagnosticoIndustrial(
            "O botão de emergência está puxado para fora (liberado)?",
            proximo_sim=reset_sensor,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Botão de emergência",
                solucao_nao="🚨 *LIBERAR BOTÃO DE EMERGÊNCIA*\n\n" +
                           "1️⃣ Puxe o botão vermelho para FORA\n" +
                           "2️⃣ Gire no sentido HORÁRIO até destravar\n" +
                           "3️⃣ Teste: pressione o botão e solte\n" +
                           "4️⃣ Verifique se volta para posição normal\n\n" +
                           "✅ *Teste agora e me diga se funcionou*",
                proximo_nao_funcionou=reset_botao_proximo
            )
        )
        
        separadora_atendimento = NoDiagnosticoIndustrial(
            "Atendimento humano necessário",
            solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                       "✅ *Diagnóstico Completo - Separadora*\n" +
                       "• Chave alavanca: FREQUÊNCIA OK ✓\n" +
                       "• Cabos reapretados: OK ✓\n" +
                       "• Teste direto no inversor: NÃO LIGOU ✗\n\n" +
                       "🔧 *Problema identificado:* Falha interna no equipamento\n" +
                       "📞 Um técnico especializado entrará em contato em breve.\n" +
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        )
        
        separadora_botao = NoDiagnosticoIndustrial(
            "Com cabo direto na entrada GND e REV do inversor, a máquina liga?",
            proximo_nao=separadora_atendimento,
            proximo_sim=NoDiagnosticoIndustrial(
                "Solução - Botão de acionamento",
                solucao_sim="🔘 *Solução: Botão de Acionamento*\n\n" +
                           "• O problema está no botão de acionamento\n" +
                           "• É necessário realizar a troca do botão\n" +
                           "• Desligue a alimentação antes da troca\n" +
                           "• Use botão compatível com o modelo\n" +
                           "• Teste após a instalação"
            )
        )
        
        separadora_cabos = NoDiagnosticoIndustrial(
            "Reaperte todos os cabos dos componentes",
            proximo_sim=separadora_botao,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Reaperto de cabos",
                solucao_nao="🔧 *Solução: Reaperto de Cabos*\n\n" +
                           "• Desligue a alimentação elétrica\n" +
                           "• Reaperte todos os terminais dos cabos\n" +
                           "• Verifique conexões soltas ou oxidadas\n" +
                           "• Teste a continuidade dos cabos\n" +
                           "• Reaplique energia e teste novamente"
            )
        )
        
        separadora_chave_proximo = NoDiagnosticoIndustrial(
            "Já reaperteu todos os cabos dos terminais?",
            proximo_sim=NoDiagnosticoIndustrial(
                "Conectou cabo direto entre GND e REV do inversor e a máquina ligou?",
                proximo_sim=NoDiagnosticoIndustrial(
                    "Solução - Botão de acionamento",
                    solucao_sim="🔘 *TROCAR BOTÃO DE ACIONAMENTO*\n\n" +
                               "✅ PROBLEMA IDENTIFICADO: Botão defeituoso\n\n" +
                               "1️⃣ DESLIGUE a chave geral\n" +
                               "2️⃣ Retire o botão atual\n" +
                               "3️⃣ Instale botão novo (mesmo modelo)\n" +
                               "4️⃣ Reconecte os fios corretamente\n" +
                               "5️⃣ LIGUE e teste\n\n" +
                               "📞 *Se precisar de ajuda na troca, chame um técnico*"
                ),
                proximo_nao=separadora_atendimento
            ),
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Reaperto de cabos",
                solucao_nao="🔧 *REAPERTAR CABOS*\n\n" +
                           "1️⃣ DESLIGUE a chave geral (SEGURANÇA!)\n" +
                           "2️⃣ Abra painel elétrico\n" +
                           "3️⃣ Reaperte TODOS os terminais\n" +
                           "4️⃣ Verifique: sem fios soltos ou oxidados\n" +
                           "5️⃣ Feche painel e LIGUE novamente\n" +
                           "6️⃣ Teste se o equipamento liga\n\n" +
                           "✅ *Teste agora e me diga se funcionou*"
            )
        )
        
        separadora_chave = NoDiagnosticoIndustrial(
            "Quando você gira a chave alavanca, o inversor mostra frequência mudando no display?",
            proximo_sim=separadora_cabos,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Chave alavanca",
                solucao_nao="🎛️ *TESTAR CHAVE ALAVANCA*\n\n" +
                           "1️⃣ Confirme: chave geral LIGADA\n" +
                           "2️⃣ Gire a alavanca: 0Hz até 50Hz\n" +
                           "3️⃣ Observe: display do inversor deve mudar\n" +
                           "4️⃣ Se não mudar: problema na chave\n" +
                           "5️⃣ Teste: meça 0-10V nos terminais\n\n" +
                           "✅ *Teste agora e me diga se funcionou*",
                proximo_nao_funcionou=separadora_chave_proximo
            )
        )
        
        moinho_atendimento = NoDiagnosticoIndustrial(
            "Atendimento humano necessário",
            solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                       "✅ *Diagnóstico Completo - Moinho*\n" +
                       "• Chave alavanca: FREQUÊNCIA OK ✓\n" +
                       "• Cabos reapretados: OK ✓\n" +
                       "• Teste direto no inversor: NÃO LIGOU ✗\n\n" +
                       "🔧 *Problema identificado:* Falha interna no equipamento\n" +
                       "📞 Um técnico especializado entrará em contato em breve.\n" +
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        )
        
        moinho_botao = NoDiagnosticoIndustrial(
            "Com cabo direto na entrada GND e REV do inversor, a máquina liga?",
            proximo_nao=moinho_atendimento,
            proximo_sim=NoDiagnosticoIndustrial(
                "Solução - Botão de acionamento",
                solucao_sim="🔘 *Solução: Botão de Acionamento*\n\n" +
                           "• O problema está no botão de acionamento\n" +
                           "• É necessário realizar a troca do botão\n" +
                           "• Desligue a alimentação antes da troca\n" +
                           "• Use botão compatível com o modelo\n" +
                           "• Teste após a instalação\n\n" +
                           "⚠️ *Se não funcionar, procure assistência técnica*"
            )
        )
        
        moinho_cabos = NoDiagnosticoIndustrial(
            "Reaperte todos os cabos dos componentes",
            proximo_sim=moinho_botao,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Reaperto de cabos",
                solucao_nao="🔧 *REAPERTAR CABOS*\n\n" +
                           "1️⃣ DESLIGUE a chave geral (SEGURANÇA!)\n" +
                           "2️⃣ Abra painel elétrico\n" +
                           "3️⃣ Reaperte TODOS os terminais\n" +
                           "4️⃣ Verifique: sem fios soltos ou oxidados\n" +
                           "5️⃣ Feche painel e LIGUE novamente\n" +
                           "6️⃣ Teste se o equipamento liga\n\n" +
                           "✅ *Teste agora e me diga se funcionou*"
            )
        )
        
        moinho_chave_proximo = separadora_chave_proximo
        
        moinho_chave = NoDiagnosticoIndustrial(
            "Quando você gira a chave alavanca, o inversor mostra frequência mudando no display?",
            proximo_sim=moinho_cabos,
            proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Chave alavanca",
                solucao_nao="🎛️ *Solução: Chave Alavanca*\n\n" +
                           "• Verifique a chave geral de alimentação\n" +
                           "• Teste os cabos de baixo com os de cima\n" +
                           "• Verifique se há tensão na entrada do inversor\n" +
                           "• Confirme se o inversor está recebendo sinal\n" +
                           "• Teste com multímetro se necessário\n\n" +
                           "❓ *A solução funcionou?*",
                proximo_nao_funcionou=moinho_chave_proximo
            )
        )
        
        triturador_atendimento = NoDiagnosticoIndustrial(
            "Atendimento humano necessário",
            solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                       "✅ *Diagnóstico Completo - Triturador*\n" +
                       "• Chave alavanca: FREQUÊNCIA OK ✓\n" +
                       "• Cabos reapretados: OK ✓\n" +
                       "• Teste direto no inversor: NÃO LIGOU ✗\n\n" +
                       "🔧 *Problema identificado:* Falha interna no equipamento\n" +
                       "📞 Um técnico especializado entrará em contato em breve.\n" +
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        )
        
        acessorio_atendimento = NoDiagnosticoIndustrial(
            "Atendimento humano necessário",
            solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                       "✅ *Diagnóstico Completo - Acessório*\n" +
                       "• Chave alavanca: FREQUÊNCIA OK ✓\n" +
                       "• Cabos reapretados: OK ✓\n" +
                       "• Teste direto no inversor: NÃO LIGOU ✗\n\n" +
                       "🔧 *Problema identificado:* Falha interna no equipamento\n" +
                       "📞 Um técnico especializado entrará em contato em breve.\n" +
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        )
        
        sobrecorrente_atendimento = NoDiagnosticoIndustrial(
            "Atendimento humano necessário",
            solucao_sim="👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" +
                       "✅ *Diagnóstico Completo - Sobrecorrente*\n" +
                       "• Chave alavanca: FREQUÊNCIA OK ✓\n" +
                       "• Cabos reapretados: OK ✓\n" +
                       "• Teste direto no inversor: NÃO LIGOU ✗\n\n" +
                       "🔧 *Problema identificado:* Falha interna no equipamento\n" +
                       "📞 Um técnico especializado entrará em contato em breve.\n" +
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        )
        
        triturador_chave = NoDiagnosticoIndustrial(
            "A chave alavanca está aumentando e diminuindo a frequência do inversor?",
            proximo_sim=NoDiagnosticoIndustrial(
                "Reaperte todos os cabos dos componentes",
                proximo_sim=NoDiagnosticoIndustrial(
                    "Conectou cabo direto entre GND e REV do inversor e a máquina ligou?",
                    proximo_sim=NoDiagnosticoIndustrial(
                        "Solução - Botão de acionamento",
                        solucao_sim="🔘 *Solução: Botão de Acionamento*\n\n" +
                                   "• O problema está no botão de acionamento\n" +
                                   "• É necessário realizar a troca do botão\n" +
                                   "• Desligue a alimentação antes da troca\n" +
                                   "• Use botão compatível com o modelo\n" +
                                   "• Teste após a instalação\n\n" +
                                   "⚠️ *Se não funcionar, procure assistência técnica*"
                    ),
                    proximo_nao=triturador_atendimento
                ),
                proximo_nao=NoDiagnosticoIndustrial(
                    "Solução - Reaperto de cabos",
                    solucao_nao="🔧 *Solução: Reaperto de Cabos*\n\n" +
                               "• Desligue a alimentação elétrica\n" +
                               "• Reaperte todos os terminais dos cabos\n" +
                               "• Verifique conexões soltas ou oxidadas\n" +
                               "• Teste a continuidade dos cabos\n" +
                               "• Reaplique energia e teste novamente\n\n" +
                               "⚠️ *Se não funcionar, procure assistência técnica*"
                )
            ),
                proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Chave alavanca",
                solucao_nao="🎛️ *TESTAR CHAVE ALAVANCA*\n\n" +
                           "1️⃣ Confirme: chave geral LIGADA\n" +
                           "2️⃣ Gire a alavanca: 0Hz até 50Hz\n" +
                           "3️⃣ Observe: display do inversor deve mudar\n" +
                           "4️⃣ Se não mudar: problema na chave\n" +
                           "5️⃣ Teste: meça 0-10V nos terminais\n\n" +
                           "✅ *Teste agora e me diga se funcionou*",
                proximo_nao_funcionou=separadora_chave_proximo
            )
        )
        
        acessorio_chave = NoDiagnosticoIndustrial(
            "A chave alavanca está aumentando e diminuindo a frequência do inversor?",
            proximo_sim=NoDiagnosticoIndustrial(
                "Reaperte todos os cabos dos componentes",
                proximo_sim=NoDiagnosticoIndustrial(
                    "Conectou cabo direto entre GND e REV do inversor e a máquina ligou?",
                    proximo_sim=NoDiagnosticoIndustrial(
                        "Solução - Botão de acionamento",
                        solucao_sim="🔘 *Solução: Botão de Acionamento*\n\n" +
                                   "• O problema está no botão de acionamento\n" +
                                   "• É necessário realizar a troca do botão\n" +
                                   "• Desligue a alimentação antes da troca\n" +
                                   "• Use botão compatível com o modelo\n" +
                                   "• Teste após a instalação\n\n" +
                                   "⚠️ *Se não funcionar, procure assistência técnica*"
                    ),
                    proximo_nao=acessorio_atendimento
                ),
                proximo_nao=NoDiagnosticoIndustrial(
                    "Solução - Reaperto de cabos",
                    solucao_nao="🔧 *Solução: Reaperto de Cabos*\n\n" +
                               "• Desligue a alimentação elétrica\n" +
                               "• Reaperte todos os terminais dos cabos\n" +
                               "• Verifique conexões soltas ou oxidadas\n" +
                               "• Teste a continuidade dos cabos\n" +
                               "• Reaplique energia e teste novamente\n\n" +
                               "⚠️ *Se não funcionar, procure assistência técnica*"
                )
            ),
                proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Chave alavanca",
                solucao_nao="🎛️ *TESTAR CHAVE ALAVANCA*\n\n" +
                           "1️⃣ Confirme: chave geral LIGADA\n" +
                           "2️⃣ Gire a alavanca: 0Hz até 50Hz\n" +
                           "3️⃣ Observe: display do inversor deve mudar\n" +
                           "4️⃣ Se não mudar: problema na chave\n" +
                           "5️⃣ Teste: meça 0-10V nos terminais\n\n" +
                           "✅ *Teste agora e me diga se funcionou*",
                proximo_nao_funcionou=separadora_chave_proximo
            )
        )
        
        sobrecorrente_chave = NoDiagnosticoIndustrial(
            "A chave alavanca está aumentando e diminuindo a frequência do inversor?",
            proximo_sim=NoDiagnosticoIndustrial(
                "Reaperte todos os cabos dos componentes",
                proximo_sim=NoDiagnosticoIndustrial(
                    "Conectou cabo direto entre GND e REV do inversor e a máquina ligou?",
                    proximo_sim=NoDiagnosticoIndustrial(
                        "Solução - Botão de acionamento",
                        solucao_sim="🔘 *Solução: Botão de Acionamento*\n\n" +
                                   "• O problema está no botão de acionamento\n" +
                                   "• É necessário realizar a troca do botão\n" +
                                   "• Desligue a alimentação antes da troca\n" +
                                   "• Use botão compatível com o modelo\n" +
                                   "• Teste após a instalação\n\n" +
                                   "⚠️ *Se não funcionar, procure assistência técnica*"
                    ),
                    proximo_nao=sobrecorrente_atendimento
                ),
                proximo_nao=NoDiagnosticoIndustrial(
                    "Solução - Reaperto de cabos",
                    solucao_nao="🔧 *Solução: Reaperto de Cabos*\n\n" +
                               "• Desligue a alimentação elétrica\n" +
                               "• Reaperte todos os terminais dos cabos\n" +
                               "• Verifique conexões soltas ou oxidadas\n" +
                               "• Teste a continuidade dos cabos\n" +
                               "• Reaplique energia e teste novamente\n\n" +
                               "⚠️ *Se não funcionar, procure assistência técnica*"
                )
            ),
                proximo_nao=NoDiagnosticoIndustrial(
                "Solução - Chave alavanca",
                solucao_nao="🎛️ *TESTAR CHAVE ALAVANCA*\n\n" +
                           "1️⃣ Confirme: chave geral LIGADA\n" +
                           "2️⃣ Gire a alavanca: 0Hz até 50Hz\n" +
                           "3️⃣ Observe: display do inversor deve mudar\n" +
                           "4️⃣ Se não mudar: problema na chave\n" +
                           "5️⃣ Teste: meça 0-10V nos terminais\n\n" +
                           "✅ *Teste agora e me diga se funcionou*",
                proximo_nao_funcionou=separadora_chave_proximo
            )
        )

        return {
            "1": reset_botao,
            "2": separadora_chave,
            "3": moinho_chave,
            "4": triturador_chave,
            "5": acessorio_chave,
            "6": sobrecorrente_chave
        }
    
    def iniciar_diagnostico(self) -> str:
        self.historico = []
        self.equipamento_selecionado = None
        
        menu_texto = "🔧 *Diagnóstico de Equipamentos Industriais*\n\n"
        menu_texto += "Escolha qual problema está ocorrendo no seu equipamento:\n\n"
        
        for key, problema in self.menu_principal.items():
            menu_texto += f"{key} - {problema}\n"
        
        menu_texto += "\n📱 Digite o número correspondente ao seu problema"
        
        return menu_texto
    
    def processar_selecao_menu(self, selecao: str) -> Tuple[str, bool]:
        selecao_limpa = selecao.strip()
        
        if selecao_limpa not in self.menu_principal:
            return "❌ Opção inválida. Digite um número de 1 a 6.", False
        
        self.equipamento_selecionado = selecao_limpa
        problema_nome = self.menu_principal[selecao_limpa]
        no_inicial = self.diagnosticos[selecao_limpa]
        
        self.historico = [no_inicial]
        
        return f"🔧 *Diagnóstico: {problema_nome}*\n\n" + \
               f"📋 *Pergunta 1:* {no_inicial.pergunta}\n\n" + \
               f"Responda: *SIM* ou *NÃO*", True
    
    def processar_resposta(self, resposta: str) -> Tuple[str, bool]:
        if not self.historico:
            return "❌ Erro: Nenhum diagnóstico em andamento. Digite /iniciar para começar.", False
        
        if self.aguardando_confirmacao_solucao:
            return self._processar_confirmacao_solucao(resposta)
        
        no_atual = self.historico[-1]
        resposta_limpa = resposta.strip().lower()
        
        if resposta_limpa in ['sim', 's', 'yes', 'y', '1']:
            proximo_no = no_atual.proximo_sim
            solucao = no_atual.solucao_sim
        elif resposta_limpa in ['nao', 'não', 'n', 'no', '0']:
            proximo_no = no_atual.proximo_nao
            solucao = no_atual.solucao_nao
        else:
            return "❌ Por favor, responda apenas *SIM* ou *NÃO*", False
        
        if solucao:
            if hasattr(no_atual, 'proximo_nao_funcionou') and no_atual.proximo_nao_funcionou:
                self.aguardando_confirmacao_solucao = True
                self.no_solucao_atual = no_atual
                return f"{solucao}\n\n" + \
                       f"Responda: *SIM* (funcionou) ou *NÃO* (não funcionou)", False
            else:
                return f"{solucao}\n\n" + \
                       f"🔄 *Precisa de mais ajuda?*\n" + \
                       f"Digite /iniciar para novo diagnóstico\n" + \
                       f"Digite /atendente para falar com técnico", True
        elif proximo_no:
            self.historico.append(proximo_no)
            numero_pergunta = len(self.historico)
            return f"📋 *Pergunta {numero_pergunta}:* {proximo_no.pergunta}\n\n" + \
                   f"Responda: *SIM* ou *NÃO*", False
        else:
            return "❌ Erro no diagnóstico. Digite /iniciar para recomeçar.", False
    
    def _processar_confirmacao_solucao(self, resposta: str) -> Tuple[str, bool]:
        resposta_limpa = resposta.strip().lower()
        
        if resposta_limpa in ['sim', 's', 'yes', 'y', '1']:
            self.aguardando_confirmacao_solucao = False
            self.no_solucao_atual = None
            return f"✅ *Excelente! Problema resolvido!*\n\n" + \
                   f"🎉 A solução funcionou e seu equipamento está operando normalmente.\n\n" + \
                   f"🔄 *Precisa de mais ajuda?*\n" + \
                   f"Digite /iniciar para novo diagnóstico\n" + \
                   f"Digite /atendente para falar com técnico", True
        
        elif resposta_limpa in ['nao', 'não', 'n', 'no', '0']:
            if self.no_solucao_atual and self.no_solucao_atual.proximo_nao_funcionou:
                proximo_no = self.no_solucao_atual.proximo_nao_funcionou
                self.historico.append(proximo_no)
                self.aguardando_confirmacao_solucao = False
                self.no_solucao_atual = None
                
                numero_pergunta = len(self.historico)
                return f"⚠️ *Solução não funcionou. Vamos para o próximo passo.*\n\n" + \
                       f"📋 *Pergunta {numero_pergunta}:* {proximo_no.pergunta}\n\n" + \
                       f"Responda: *SIM* ou *NÃO*", False
            else:
                self.aguardando_confirmacao_solucao = False
                self.no_solucao_atual = None
                return f"⚠️ *Solução não funcionou*\n\n" + \
                       f"👨‍🔧 *Transferindo para Atendimento Técnico*\n\n" + \
                       f"🔧 A solução não resolveu o problema.\n" + \
                       f"📞 Um técnico especializado entrará em contato em breve.\n" + \
                       f"⏰ Tempo médio de resposta: 5-15 minutos\n\n" + \
                       f"🔄 *Precisa de mais ajuda?*\n" + \
                       f"Digite /iniciar para novo diagnóstico", True
        else:
            return "❌ Por favor, responda apenas *SIM* (funcionou) ou *NÃO* (não funcionou)", False
    
    def obter_historico(self) -> List[str]:
        if not self.equipamento_selecionado:
            return []
        
        problema_nome = self.menu_principal.get(self.equipamento_selecionado, "Problema desconhecido")
        historico_texto = [f"Problema: {problema_nome}"]
        historico_texto.extend([f"• {no.pergunta}" for no in self.historico])
        return historico_texto
    
    def transferir_atendente(self) -> str:
        historico_texto = "\n".join(self.obter_historico())
        
        return f"👨‍💻 *Transferindo para Atendente Técnico*\n\n" + \
               f"📋 *Informações coletadas:*\n{historico_texto}\n\n" + \
               f"🔗 Um técnico especializado entrará em contato em breve.\n" + \
               f"⏰ Tempo médio de resposta: 5-15 minutos\n\n" + \
               f"💡 *Dica:* Enquanto aguarda, você pode tentar as soluções sugeridas acima."
