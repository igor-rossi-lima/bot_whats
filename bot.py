# deixar whatsapp web ja conectado e uma planilha com o nome e numero de telefone para fazer o envio da mensagem desejada
import pyautogui
import openpyxl
import webbrowser
from urllib.parse import quote
from time import sleep

workbook = openpyxl.load_workbook('bot_whats/contatos_whats.xlsx')
planilha = workbook['Planilha1']



for item in planilha.iter_rows(min_row=2):
    telefone = item[0].value
    contato = item[1].value

    mensagem = f"Oi {contato}, você esta recebendo uma mensagem automatica pelo meu chatbot"
    
    try:
        link_whatsweb = f"https://web.whatsapp.com/send?phone={telefone}&text={quote(mensagem)}"
        webbrowser.open(link_whatsweb)
        sleep(10)
        pyautogui.press('enter')
        sleep(3)
        pyautogui.hotkey('ctrl','w')
        sleep(2)
    except:
        print(f'Não foi possivel enviar a mensagem do contato {contato}')
        with open('erros.csv','a', newline='', encoding='utf-8') as arquivo:
            arquivo.write(f'{telefone},{contato}')
