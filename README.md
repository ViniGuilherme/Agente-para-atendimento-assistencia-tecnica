# 🔧 Assistente Virtual WhatsApp - Diagnóstico de Notebook

Um assistente virtual inteligente que guia clientes no diagnóstico de problemas em notebooks através do WhatsApp, usando perguntas de sim ou não em uma árvore de decisão estruturada.

## 🚀 Funcionalidades

- **Diagnóstico Automatizado**: Sistema de perguntas sim/não para identificar problemas
- **Árvore de Decisão**: Fluxo lógico que leva a soluções específicas
- **Soluções Imediatas**: Sugestões práticas para resolver problemas comuns
- **Transferência Inteligente**: Encaminha para atendente humano com histórico completo
- **Interface WhatsApp**: Integração completa com WhatsApp Business API

## 📋 Como Funciona

1. **Relato Inicial**: Cliente descreve o problema ("meu notebook não liga")
2. **Perguntas Direcionadas**: Bot faz perguntas específicas (sim/não)
3. **Diagnóstico Progressivo**: Identifica a causa através de eliminação
4. **Soluções Práticas**: Oferece tentativas de solução imediata
5. **Escalação Inteligente**: Se não resolver, transfere com contexto completo

## 🛠️ Instalação

### Pré-requisitos

- Python 3.7+
- Conta WhatsApp Business
- Acesso à API do WhatsApp Business

### Passo a Passo

1. **Clone o repositório**:
```bash
git clone <seu-repositorio>
cd assistente-whatsapp
```

2. **Instale as dependências**:
```bash
pip install -r requirements.txt
```

3. **Configure as variáveis de ambiente**:
```bash
cp config_example.env .env
# Edite o arquivo .env com suas credenciais
```

4. **Execute o bot**:
```bash
python whatsapp_bot.py
```

## ⚙️ Configuração WhatsApp Business API

### 1. Obter Credenciais

- **WHATSAPP_TOKEN**: Token de acesso da sua aplicação
- **WHATSAPP_PHONE_ID**: ID do seu número de telefone
- **WHATSAPP_VERIFY_TOKEN**: Token para verificação do webhook

### 2. Configurar Webhook

- **URL**: `https://seu-dominio.com/webhook`
- **Verificar Token**: Use o mesmo valor de `WHATSAPP_VERIFY_TOKEN`
- **Campos**: `messages` e `message_deliveries`

### 3. Testar Conexão

Acesse: `http://localhost:5000` para verificar se o bot está online.

## 📱 Como Usar

### Comandos Disponíveis

- `/iniciar` - Começar diagnóstico
- `/atendente` - Falar com técnico humano  
- `/ajuda` - Mostrar comandos disponíveis
- `/cancelar` - Cancelar diagnóstico atual

### Fluxo de Diagnóstico

1. Cliente envia `/iniciar`
2. Bot faz primeira pergunta
3. Cliente responde SIM ou NÃO
4. Bot continua com próximas perguntas
5. Chega a uma solução específica
6. Se necessário, transfere para humano

## 🔍 Exemplos de Diagnóstico

### Problema: Notebook não liga

```
Cliente: "Meu notebook não liga"
Bot: "Seu notebook não liga de forma alguma?"
Cliente: "SIM"
Bot: "Algum LED acende no notebook?"
Cliente: "NÃO" 
Bot: "Já testou em outra tomada?"
Cliente: "NÃO"
Bot: "⚡ Solução: Teste a tomada..."
```

### Problema: Notebook trava

```
Cliente: "/iniciar"
Bot: "Seu notebook não liga de forma alguma?"
Cliente: "NÃO"
Bot: "A tela fica preta mas você ouve sons do sistema?"
Cliente: "SIM"
Bot: "🖥️ Solução: Problema de vídeo..."
```

## 🏗️ Estrutura do Projeto

```
assistente-whatsapp/
├── whatsapp_bot.py          # Bot principal e API Flask
├── diagnostico_arvore.py    # Lógica de diagnóstico e árvore
├── requirements.txt         # Dependências Python
├── config_example.env       # Exemplo de configuração
└── README.md               # Este arquivo
```

## 🔧 Personalização

### Adicionar Novos Problemas

Edite `diagnostico_arvore.py` para incluir novos cenários:

```python
novo_problema = NoDiagnostico(
    "Sua pergunta aqui?",
    proximo_sim=solucao_sim,
    proximo_nao=solucao_nao
)
```

### Modificar Soluções

Atualize as mensagens de solução no arquivo `diagnostico_arvore.py`:

```python
solucao = NoDiagnostico(
    "Problema identificado",
    solucao_sim="🔧 Sua solução personalizada aqui..."
)
```

## 🌐 Deploy

### Opções de Hospedagem

- **Heroku**: Deploy direto com Procfile
- **Railway**: Deploy automático via GitHub
- **VPS**: Ubuntu/CentOS com nginx + gunicorn
- **Docker**: Container com docker-compose

### Variáveis de Ambiente

```bash
export WHATSAPP_TOKEN="seu_token"
export WHATSAPP_PHONE_ID="seu_phone_id"
export WHATSAPP_VERIFY_TOKEN="seu_verify_token"
```

## 📊 Monitoramento

### Endpoints de Status

- `GET /status` - Status do bot e diagnósticos ativos
- `GET /` - Interface web de monitoramento
- `POST /webhook` - Recebe mensagens do WhatsApp

### Logs

O bot registra automaticamente:
- Mensagens recebidas
- Respostas enviadas
- Erros de API
- Diagnósticos completados

## 🚨 Troubleshooting

### Problemas Comuns

1. **Webhook não recebe mensagens**
   - Verifique se a URL está acessível publicamente
   - Confirme se o token de verificação está correto

2. **Erro ao enviar mensagens**
   - Verifique se o token de acesso está válido
   - Confirme se o número está verificado

3. **Diagnóstico não funciona**
   - Verifique se as dependências estão instaladas
   - Confirme se o arquivo `diagnostico_arvore.py` está correto

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

- **Email**: suporte@exemplo.com
- **WhatsApp**: +55 11 99999-9999
- **GitHub Issues**: Para reportar bugs ou sugerir melhorias

---

**Desenvolvido com ❤️ para facilitar o suporte técnico via WhatsApp**
