"""
Árvore de decisão para diagnóstico de problemas em notebooks
"""
from typing import Dict, List, Optional, Tuple

class NoDiagnostico:
    def __init__(self, pergunta: str, solucao_sim: Optional[str] = None, 
                 solucao_nao: Optional[str] = None, proximo_sim: Optional['NoDiagnostico'] = None,
                 proximo_nao: Optional['NoDiagnostico'] = None):
        self.pergunta = pergunta
        self.solucao_sim = solucao_sim
        self.solucao_nao = solucao_nao
        self.proximo_sim = proximo_sim
        self.proximo_nao = proximo_nao

class ArvoreDiagnostico:
    def __init__(self):
        self.raiz = self._construir_arvore()
        self.historico = []
        
    def _construir_arvore(self) -> NoDiagnostico:
        """Constrói a árvore de decisão para diagnóstico de notebooks"""
        
        # Nós finais (folhas)
        carregador_defeituoso = NoDiagnostico(
            "Carregador defeituoso identificado",
            "🔌 *Solução: Troque o carregador por um novo*\n\n" +
            "• Teste com outro carregador compatível\n" +
            "• Verifique se a ponta está firme no notebook\n" +
            "• Se funcionar, o problema era o carregador original"
        )
        
        bateria_morta = NoDiagnostico(
            "Bateria descarregada ou com defeito",
            "🔋 *Solução: Problema na bateria*\n\n" +
            "• Conecte o carregador e aguarde 30 minutos\n" +
            "• Se não carregar, a bateria pode estar com defeito\n" +
            "• Teste sem a bateria (só com carregador)\n" +
            "• Considere trocar a bateria"
        )
        
        problema_tomada = NoDiagnostico(
            "Problema na fonte de energia",
            "⚡ *Solução: Teste a tomada*\n\n" +
            "• Teste em outra tomada\n" +
            "• Use um multímetro para verificar tensão\n" +
            "• Teste com um estabilizador/no-break\n" +
            "• Verifique se a tomada tem energia"
        )
        
        problema_hardware = NoDiagnostico(
            "Possível problema de hardware interno",
            "🔧 *Solução: Problema interno*\n\n" +
            "• Faça um reset completo (remova bateria e carregador por 5 min)\n" +
            "• Teste a memória RAM (remova e recoloque)\n" +
            "• Verifique se há ruídos estranhos\n" +
            "• Se persistir, precisa de assistência técnica"
        )
        
        problema_software = NoDiagnostico(
            "Problema relacionado ao software",
            "💻 *Solução: Problemas de software*\n\n" +
            "• Pressione F8/F12 na inicialização para modo seguro\n" +
            "• Tente restaurar sistema para ponto anterior\n" +
            "• Verifique se não há vírus\n" +
            "• Considere formatação se necessário"
        )
        
        problema_tela = NoDiagnostico(
            "Problema na tela ou vídeo",
            "🖥️ *Solução: Problema de vídeo*\n\n" +
            "• Conecte um monitor externo para testar\n" +
            "• Verifique os cabos de vídeo\n" +
            "• Teste com teclas de função (Fn + F4/F5/F6)\n" +
            "• Pode ser problema na placa de vídeo"
        )
        
        problema_teclado = NoDiagnostico(
            "Problema no teclado",
            "⌨️ *Solução: Problema no teclado*\n\n" +
            "• Teste teclas individuais\n" +
            "• Verifique se há sujeira entre as teclas\n" +
            "• Use um teclado USB externo para testar\n" +
            "• Pode precisar de limpeza ou troca"
        )
        
        problema_som = NoDiagnostico(
            "Problema no sistema de áudio",
            "🔊 *Solução: Problema de áudio*\n\n" +
            "• Verifique se o volume não está mudo\n" +
            "• Teste com fones de ouvido\n" +
            "• Atualize drivers de áudio\n" +
            "• Verifique configurações de som"
        )
        
        # Nós intermediários
        testa_carregador = NoDiagnostico(
            "O notebook carrega normalmente? (LED do carregador acende)",
            proximo_sim=self._criar_no_bateria(),
            proximo_nao=carregador_defeituoso
        )
        
        testa_bateria = NoDiagnostico(
            "O notebook liga apenas com o carregador conectado?",
            proximo_sim=bateria_morta,
            proximo_nao=problema_hardware
        )
        
        testa_tomada = NoDiagnostico(
            "Já testou em outra tomada?",
            proximo_sim=testa_carregador,
            proximo_nao=problema_tomada
        )
        
        testa_led = NoDiagnostico(
            "Algum LED acende no notebook? (power, bateria, etc.)",
            proximo_sim=self._criar_no_software(),
            proximo_nao=testa_tomada
        )
        
        testa_boot = NoDiagnostico(
            "O notebook inicia mas trava na tela inicial?",
            proximo_sim=problema_software,
            proximo_nao=self._criar_no_funcionamento()
        )
        
        testa_tela = NoDiagnostico(
            "A tela fica preta mas você ouve sons do sistema?",
            proximo_sim=problema_tela,
            proximo_nao=testa_boot
        )
        
        # Nó raiz
        return NoDiagnostico(
            "Seu notebook não liga de forma alguma?",
            proximo_nao=testa_tela,
            proximo_sim=testa_led
        )
    
    def _criar_no_bateria(self):
        return NoDiagnostico(
            "O notebook funciona normalmente quando conectado?",
            proximo_sim=NoDiagnostico(
                "A bateria dura pouco tempo?",
                proximo_sim=NoDiagnostico(
                    "Solução para bateria com pouca duração",
                    solucao_sim="🔋 *Bateria com pouca duração*\n\n" +
                    "• Calibre a bateria (descarregue completamente e recarregue)\n" +
                    "• Verifique configurações de economia de energia\n" +
                    "• Feche programas desnecessários\n" +
                    "• Considere trocar a bateria se for muito antiga"
                ),
                proximo_nao=NoDiagnostico(
                    "Solução - Notebook funcionando",
                    solucao_sim="✅ *Notebook funcionando normalmente*\n\n" +
                    "• Continue usando normalmente\n" +
                    "• Mantenha o carregador sempre por perto\n" +
                    "• Faça backup regular dos dados"
                )
            ),
            proximo_nao=NoDiagnostico(
                "Solução - Problema de alimentação",
                solucao_nao="⚡ *Problema de alimentação*\n\n" +
                "• Verifique se o carregador está bem conectado\n" +
                "• Teste com outro carregador\n" +
                "• Pode ser problema na placa-mãe\n" +
                "• Procure assistência técnica"
            )
        )
    
    def _criar_no_software(self):
        return NoDiagnostico(
            "O notebook mostra alguma tela ou trava em algum ponto?",
            proximo_sim=testa_tela,
            proximo_nao=NoDiagnostico(
                "Solução - Notebook com LED mas sem tela",
                solucao_nao="🖥️ *LED liga mas tela não funciona*\n\n" +
                "• Pressione Ctrl+Alt+Del para reiniciar\n" +
                "• Teste com monitor externo\n" +
                "• Verifique se não está em modo de hibernação\n" +
                "• Pode ser problema na placa de vídeo"
            )
        )
    
    def _criar_no_funcionamento(self):
        return NoDiagnostico(
            "Qual problema específico você está enfrentando?",
            proximo_sim=NoDiagnostico(
                "O notebook trava ou fica lento?",
                proximo_sim=NoDiagnostico(
                    "Solução - Notebook travando",
                    solucao_sim="🐌 *Notebook travando ou lento*\n\n" +
                    "• Feche programas desnecessários\n" +
                    "• Reinicie o notebook\n" +
                    "• Execute limpeza de disco\n" +
                    "• Verifique se há vírus\n" +
                    "• Considere adicionar mais memória RAM"
                ),
                proximo_nao=NoDiagnostico(
                    "Problema no teclado ou som?",
                    proximo_sim=problema_teclado,
                    proximo_nao=problema_som
                )
            ),
            proximo_nao=NoDiagnostico(
                "Solução - Notebook funcionando",
                solucao_nao="✅ *Notebook funcionando normalmente*\n\n" +
                "• Ótimo! Seu notebook está funcionando\n" +
                "• Mantenha-o sempre atualizado\n" +
                "• Faça backup regular dos dados"
            )
        )
    
    def iniciar_diagnostico(self) -> str:
        """Inicia o processo de diagnóstico"""
        self.historico = [self.raiz]
        return f"🔧 *Diagnóstico de Notebook*\n\n" + \
               f"Vou te ajudar a identificar o problema!\n\n" + \
               f"📋 *Pergunta 1:* {self.raiz.pergunta}\n\n" + \
               f"Responda: *SIM* ou *NÃO*"
    
    def processar_resposta(self, resposta: str) -> Tuple[str, bool]:
        """
        Processa a resposta do usuário e retorna a próxima pergunta ou solução
        Retorna: (mensagem, diagnóstico_completo)
        """
        if not self.historico:
            return "❌ Erro: Nenhum diagnóstico em andamento. Digite /iniciar para começar.", False
        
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
            # Diagnóstico completo - chegou a uma solução
            return f"{solucao}\n\n" + \
                   f"🔄 *Precisa de mais ajuda?*\n" + \
                   f"Digite /iniciar para novo diagnóstico\n" + \
                   f"Digite /atendente para falar com técnico", True
        elif proximo_no:
            # Continua o diagnóstico
            self.historico.append(proximo_no)
            numero_pergunta = len(self.historico)
            return f"📋 *Pergunta {numero_pergunta}:* {proximo_no.pergunta}\n\n" + \
                   f"Responda: *SIM* ou *NÃO*", False
        else:
            return "❌ Erro no diagnóstico. Digite /iniciar para recomeçar.", False
    
    def obter_historico(self) -> List[str]:
        """Retorna o histórico de perguntas feitas"""
        return [no.pergunta for no in self.historico]
    
    def transferir_atendente(self) -> str:
        """Prepara informações para transferência ao atendente humano"""
        historico_texto = "\n".join([f"• {pergunta}" for pergunta in self.obter_historico()])
        
        return f"👨‍💻 *Transferindo para Atendente Humano*\n\n" + \
               f"📋 *Informações coletadas:*\n{historico_texto}\n\n" + \
               f"🔗 Um técnico especializado entrará em contato em breve.\n" + \
               f"⏰ Tempo médio de resposta: 5-15 minutos\n\n" + \
               f"💡 *Dica:* Enquanto aguarda, você pode tentar as soluções sugeridas acima."
