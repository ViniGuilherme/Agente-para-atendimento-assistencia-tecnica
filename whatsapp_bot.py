import os
import json
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from diagnostico_industrial import ArvoreDiagnosticoIndustrial

app = Flask(__name__)
CORS(app)

WHATSAPP_TOKEN = os.getenv('WHATSAPP_TOKEN', 'SEU_TOKEN_AQUI')
WHATSAPP_PHONE_ID = os.getenv('WHATSAPP_PHONE_ID', 'SEU_PHONE_ID_AQUI')
WHATSAPP_VERIFY_TOKEN = os.getenv('WHATSAPP_VERIFY_TOKEN', 'SEU_VERIFY_TOKEN_AQUI')

diagnosticos_ativos = {}

class WhatsAppBot:
    def __init__(self):
        self.base_url = f"https://graph.facebook.com/v17.0/{WHATSAPP_PHONE_ID}/messages"
        self.headers = {
            'Authorization': f'Bearer {WHATSAPP_TOKEN}',
            'Content-Type': 'application/json'
        }
    
    def enviar_mensagem(self, numero_telefone: str, mensagem: str):
        data = {
            "messaging_product": "whatsapp",
            "to": numero_telefone,
            "type": "text",
            "text": {"body": mensagem}
        }
        
        try:
            response = requests.post(self.base_url, headers=self.headers, json=data)
            return response.status_code == 200
        except Exception as e:
            print(f"Erro ao enviar mensagem: {e}")
            return False
    
    def processar_mensagem(self, numero_telefone: str, texto: str) -> str:
        texto_limpo = texto.strip().lower()
        
        if texto_limpo in ['/iniciar', '/start', 'iniciar', 'começar']:
            if numero_telefone not in diagnosticos_ativos:
                diagnosticos_ativos[numero_telefone] = ArvoreDiagnosticoIndustrial()
            
            return diagnosticos_ativos[numero_telefone].iniciar_diagnostico()
        
        elif texto_limpo in ['/atendente', '/humano', 'atendente', 'técnico']:
            if numero_telefone in diagnosticos_ativos:
                return diagnosticos_ativos[numero_telefone].transferir_atendente()
            else:
                return "👨‍💻 *Transferindo para Atendente*\n\n" + \
                       "Um técnico especializado entrará em contato em breve.\n" + \
                       "⏰ Tempo médio de resposta: 5-15 minutos"
        
        elif texto_limpo in ['/ajuda', '/help', 'ajuda']:
            return self._obter_ajuda()
        
        elif texto_limpo in ['/cancelar', '/sair', 'cancelar', 'sair']:
            if numero_telefone in diagnosticos_ativos:
                del diagnosticos_ativos[numero_telefone]
            return "❌ *Diagnóstico cancelado*\n\nDigite /iniciar para começar um novo diagnóstico."
        
        if numero_telefone in diagnosticos_ativos:
            diagnostico = diagnosticos_ativos[numero_telefone]
            
            if not diagnostico.equipamento_selecionado:
                resposta, continua = diagnostico.processar_selecao_menu(texto)
                return resposta
            
            resposta, completo = diagnostico.processar_resposta(texto)
            
            if completo:
                del diagnosticos_ativos[numero_telefone]
            
            return resposta
        return self._obter_ajuda()
    
    def _obter_ajuda(self) -> str:
        return f"🔧 *Assistente de Diagnóstico - Equipamentos Industriais*\n\n" + \
               f"*Comandos disponíveis:*\n" + \
               f"• /iniciar - Começar diagnóstico\n" + \
               f"• /atendente - Falar com técnico humano\n" + \
               f"• /ajuda - Mostrar esta mensagem\n" + \
               f"• /cancelar - Cancelar diagnóstico atual\n\n" + \
               f"*Como usar:*\n" + \
               f"1. Digite /iniciar para começar\n" + \
               f"2. Escolha o número do seu problema (1-6)\n" + \
               f"3. Responda SIM ou NÃO às perguntas\n" + \
               f"4. Siga as soluções sugeridas\n" + \
               f"5. Se necessário, transfira para atendente\n\n" + \
               f"💡 *Dica:* Sempre responda SIM ou NÃO para obter o melhor diagnóstico!"

bot = WhatsAppBot()

@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'GET':
        verify_token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        
        if verify_token == WHATSAPP_VERIFY_TOKEN:
            return challenge
        else:
            return 'Token inválido', 403
    
    elif request.method == 'POST':
        try:
            data = request.get_json()
            
            if 'entry' in data:
                for entry in data['entry']:
                    if 'changes' in entry:
                        for change in entry['changes']:
                            if 'value' in change and 'messages' in change['value']:
                                for message in change['value']['messages']:
                                    if message['type'] == 'text':
                                        numero_telefone = message['from']
                                        texto = message['text']['body']
                                        
                                        resposta = bot.processar_mensagem(numero_telefone, texto)
                                        bot.enviar_mensagem(numero_telefone, resposta)
            
            return jsonify({'status': 'success'})
        
        except Exception as e:
            print(f"Erro ao processar webhook: {e}")
            return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/enviar_mensagem', methods=['POST'])
def enviar_mensagem_teste():
    try:
        data = request.get_json()
        numero = data.get('numero')
        mensagem = data.get('mensagem')
        
        if not numero or not mensagem:
            return jsonify({'error': 'Número e mensagem são obrigatórios'}), 400
        
        sucesso = bot.enviar_mensagem(numero, mensagem)
        
        if sucesso:
            return jsonify({'status': 'Mensagem enviada com sucesso'})
        else:
            return jsonify({'error': 'Falha ao enviar mensagem'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/status', methods=['GET'])
def status():
    return jsonify({
        'status': 'online',
        'diagnosticos_ativos': len(diagnosticos_ativos),
        'versao': '1.0.0'
    })

@app.route('/', methods=['GET'])
def home():
    return """
    <html>
    <head>
        <title>Assistente de Diagnóstico - Equipamentos Industriais</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #25D366; text-align: center; }
            .status { background: #e8f5e8; padding: 15px; border-radius: 5px; margin: 20px 0; }
            .comandos { background: #f0f8ff; padding: 15px; border-radius: 5px; }
            .comandos code { background: #e0e0e0; padding: 2px 5px; border-radius: 3px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔧 Assistente de Diagnóstico - Equipamentos Industriais</h1>
            <div class="status">
                <h3>✅ Bot Online</h3>
                <p>O assistente virtual está funcionando e pronto para diagnosticar problemas em equipamentos industriais!</p>
            </div>
            <div class="comandos">
                <h3>📋 Comandos Disponíveis:</h3>
                <ul>
                    <li><code>/iniciar</code> - Começar diagnóstico</li>
                    <li><code>/atendente</code> - Falar com técnico humano</li>
                    <li><code>/ajuda</code> - Mostrar ajuda</li>
                    <li><code>/cancelar</code> - Cancelar diagnóstico atual</li>
                </ul>
            </div>
            <h3>🚀 Como Usar:</h3>
            <ol>
                <li>Conecte o bot ao WhatsApp Business API</li>
                <li>Envie <code>/iniciar</code> para começar</li>
                <li>Escolha o número do seu problema (1-6)</li>
                <li>Responda SIM ou NÃO às perguntas</li>
                <li>Siga as soluções sugeridas</li>
                <li>Se necessário, transfira para atendente humano</li>
            </ol>
            <h3>🔗 Endpoints:</h3>
            <ul>
                <li><code>GET /status</code> - Status do bot</li>
                <li><code>POST /webhook</code> - Webhook do WhatsApp</li>
                <li><code>POST /enviar_mensagem</code> - Enviar mensagem de teste</li>
            </ul>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    print("🤖 Iniciando Assistente de Diagnóstico...")
    print("📱 Bot WhatsApp para diagnóstico de equipamentos industriais")
    print("🔗 Configure as variáveis de ambiente:")
    print("   - WHATSAPP_TOKEN")
    print("   - WHATSAPP_PHONE_ID") 
    print("   - WHATSAPP_VERIFY_TOKEN")
    print("🌐 Acesse: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
