#Informações de login
from pathlib import Path

EMAIL = "prebenda@comshalom.org"
PASSWORD = "SaoJose@2025"

#URLs usadas no script para login ou entrar em pastas
URL_LOGIN = "https://app.clicksign.com/"
URL_FOLDERS = "https://app.clicksign.com/accounts/63052/folders/"
URL_FOLDER_TERMO = URL_FOLDERS + "266536384"
#Pasta onde está o arquivo para envio dos termos
CAMINHO_ARQUIVO_PC = 'C:/Users/melissasilva/Documents/Termo-de-filiacao/Termos-pdf'

#Texto da mensagem
SUBJECT_TEXT = f"Termo de Filiacao - Comunidade Shalom - Comunidade de Vida"
MESSAGE_TEXT = f"Prezado irmão,\n Enviamos para leitura atenta e posterior assinatura do Termo de Filiação à Comunidade de Vida na Comunidade Católica Shalom.\n Somente assine se não houver erros com os seus dados pessoais. Se houver erros, preencha o link <<Termo de filiação - Comunicação de erros e de informações>>, enviado em 11/06/2026, na live sobre o Termo de Filiação, e aguarde o documento corrigido.\n Agradecemos a atenção e seguimos unidos na missão.\n Shalom!"
