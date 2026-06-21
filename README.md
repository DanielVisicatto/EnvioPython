# 📁 WhatsApp Video Scheduler

Automação para **enviar vídeos pelo WhatsApp Web** em horários agendados,  
totalmente sem intervenção manual após o primeiro login.

> Ideal para enviar midia para vários contatos e grupos. em horários distintos sem precisar abrir o WhatsApp.

---

## Funcionalidades

- ✅ Envio automático de **arquivos de vídeo** (MP4, etc.) via WhatsApp Web.
- ✅ Suporte a **contatos individuais** e **grupos**.
- ✅ Agendamento com **data, hora e minuto** — você define a lista completa.
- ✅ **Sessão persistente** do Chrome: escaneie o QR Code uma única vez.
- ✅ **Números de telefone protegidos** por variáveis de ambiente (nada exposto no código).
- ✅ Modo **headless (invisível)** opcional: basta minimizar a janela do Chrome.

---

## Requisitos

- **Windows 10/11** (o script usa recursos nativos para fechar o Explorador de Arquivos)
- **Python 3.8+** instalado ([python.org](https://python.org))
- **Google Chrome** instalado
- Pacotes Python:
  ```powershell
  py -m pip install selenium webdriver-manager apscheduler pyautogui

## Como usar

# 1. Clone o repositório
powershell
git clone https://github.com/seu-usuario/seu-repositorio.git
cd "Envio EM Python"

# 2. Configure as variáveis de ambiente
Defina os números de telefone nas variáveis de ambiente do Windows.
Execute o PowerShell como Administrador e cole os comandos abaixo (substitua pelos números reais):

powershell
[System.Environment]::SetEnvironmentVariable('WA_NUM_MAE', '5516988030438', 'User')
[System.Environment]::SetEnvironmentVariable('WA_NUM_PAI', '5517981636153', 'User')
# ... adicione todos os contatos (veja a lista completa no arquivo config_mensagens.py)
Depois reinicie o terminal para que as variáveis sejam lidas.

# 3. Ajuste a lista de envios
Edite o arquivo src/config_mensagens.py e defina:

Os horários de envio (campo quando).
O caminho do vídeo (campo arquivo).
Os nomes das variáveis de ambiente (campo numero) – elas já devem estar definidas.
Mantenha o arquivo config_mensagens.py no .gitignore para não subir sua lista pessoal.

# 4. Execute o script
powershell
cd src
py enviar_agendado.py
Na primeira execução, uma janela do Chrome abrirá o WhatsApp Web.
Escaneie o QR Code com seu celular – a sessão será salva.

A partir daí, o script aguardará os horários programados e enviará os vídeos automaticamente.
Você pode minimizar a janela do Chrome – mas não a feche.

## Configuração dos horários
No arquivo config_mensagens.py, cada envio segue este formato:

python
{
    "numero": _numero("WA_NUM_MAE"),          # variável de ambiente
    "msg": "",                                # legenda (opcional)
    "arquivo": r"C:\...\video.mp4",          # caminho do vídeo
    "quando": datetime(2026, 6, 21, 14, 30) # ano, mês, dia, hora, minuto
}
Para grupos, use "grupo": "Nome do Grupo" no lugar de "numero".

## Proteção de dados
Os números de telefone ficam apenas nas variáveis de ambiente do Windows – nunca no código.
O arquivo config_mensagens.py pode ser adicionado ao .gitignore para não ser versionado.
A pasta src/files/ também está ignorada (seus vídeos não sobem para o Git).

## Funcionamento interno
Selenium controla o Chrome e o WhatsApp Web.

O script clica no botão + e em Photos & videos.
O caminho do arquivo é enviado ao input nativo (como se você selecionasse manualmente).
A janela do Explorador que abre é fechada automaticamente.
O botão Send é pressionado após o processamento do vídeo.
Toda a lógica de envio está em whatsapp_sender.py.

## Observações
O celular precisa estar conectado à internet para o WhatsApp Web funcionar.
A sessão do Chrome é salva em C:\WhatsAppProfile. Se você deslogar manualmente no site, precisará escanear o QR Code novamente.
Arquivos de vídeo até 64 MB são enviados como mídia; acima disso podem ser enviados como documento.
O intervalo entre envios deve ser de pelo menos 2 minutos para vídeos grandes (processamento + upload).

## Licença
MIT – sinta-se livre para usar e modificar.

Desenvolvido por Daniel Visicatto
