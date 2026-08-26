import pyautogui
import time
import pymsgbox
import pyperclip

#Pergunta ao usuário
acao = pymsgbox.confirm(text='Você quer escutar uma música? Ou adicionar música?', title='Pergunta',buttons=['escuta', 'adiciona'])

#Bote aqui o caminho da pasta onde você quer salvar as músicas
pasta = r'C:\Users\SeuUsuario\Music'

if acao == "adiciona":

    pergunta = pymsgbox.prompt(text='Qual música você quer escutar?', title='Pergunta', default='')

    if pergunta:
        #Abre o Terminal
        time.sleep(1)
        pyautogui.hotkey('win', 'x')
        time.sleep(1)
        pyautogui.press('i')
        time.sleep(2)

        #Mp3Converter e mandar o mp3 por arquivo
        arquivo = f"""python -m yt_dlp -x --audio-format mp3 --extractor-args "youtube:player_client=android,web" -o "{pasta}\%(title)s.%(ext)s" "ytsearch1:{pergunta}" """

        pyperclip.copy(arquivo)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')

    else:
        pymsgbox.alert(text='Você não digitou nenhuma música', title='Erro', button='OK')

elif acao == "escuta":

    #Abrindo a pasta de arquivos
    time.sleep(1)
    pyautogui.hotkey('win', 'e')
    time.sleep(1)
    
    pyperclip.copy(pasta)
    pyautogui.hotkey('ctrl', 'l')
    time.sleep(1)
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('enter')
    time.sleep(1)

else:
    pymsgbox.alert(text='Você não escolheu nenhuma opção', title='Erro', button='OK')