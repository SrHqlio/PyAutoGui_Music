import pyautogui
import time
import pymsgbox
import pyperclip

#Pergunta ao usuário
acao = pymsgbox.confirm(text='Você quer escutar uma música? Ou adicionar música?', title='Pergunta',buttons=['escuta', 'adiciona'])

pasta = ''

if acao == "adiciona":

    pergunta = pymsgbox.prompt(text='Qual música você quer escutar?', title='Pergunta', default='Digite o nome da música')

    if pergunta:
        #Abre o Terminal
        time.sleep(1)
        pyautogui.hotkey('win', 'x')
        time.sleep(1)
        pyautogui.press('i')
        time.sleep(2)

        #Mp3Converter e mandar o mp3 por arquivo
        arquivo = fr"""python -m yt_dlp -x --audio-format mp3 --extractor-args "youtube:player_client=android,web" -o "{pasta}\%(title)s.%(ext)s" "ytsearch1:{pergunta}" """
        pyperclip.copy(arquivo)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')
        music = pymsgbox.alert(text='A música deve está baixando nesse momento, espere o processo acabar para fecha o Terminal', title='Sucesso', button='OK')

    else:
        pymsgbox.alert(text='Você não digitou nenhuma música', title='Erro', button='OK')

elif acao == "escuta":

    mpc = pymsgbox.confirm(text='Você tem MPC?.', title='Pergunta', buttons=['Tenho', 'Não tenho'])

    if mpc == 'Tenho':
        #Abrindo MPC
        time.sleep(1)
        pyautogui.hotkey('win')
        time.sleep(1)
        pyautogui.write('mpc')
        pyautogui.press('enter')
        time.sleep(1)

        #Colocando para tocar no MPC
        time.sleep(2)
        pyautogui.hotkey('ctrl', 'q')
        time.sleep(5)
        pyautogui.hotkey('ctrl', 'l')
        pyautogui.hotkey('delete')
        time.sleep(1)
        pyautogui.write(pasta)
        pyautogui.press('enter')
        time.sleep(1)

        #Escolhendo a primeira Música
        
        time.sleep(1)
        for i in range(5):
            pyautogui.press('tab')
        time.sleep(1)
        pyautogui.press('space')
        pyautogui.press('enter')
        time.sleep(1)
        
        #Passa?
        
        while True:
            passa = pymsgbox.confirm(text= 'Você quer passar a música?', title= 'Pergunta', buttons=['Passar para cima','Pausa','Fecha Aba' ,'Passar para baixo'])
            if passa == 'Passar para cima':
                time.sleep(1)
                pyautogui.press('pageup')
                time.sleep(1)
            elif passa == 'Passar para baixo':
                time.sleep(1)
                pyautogui.press('pagedown')
                time.sleep(1)  
            elif passa == 'Pausa':
                time.sleep(1)
                pyautogui.press('space')
                time.sleep(1)        
            elif passa == 'Fecha Aba':
                time.sleep(1)
                pyautogui.hotkey('alt', 'f4')
                time.sleep(1)
                break
            else:
                time.sleep(1)
                break
            
    elif mpc == 'Não tenho':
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

        #Perguntinha
        
        perguntinha = pymsgbox.alert(text='Agora você deve escolher a música que quer escutar e apertar ENTER', title='Pergunta', button='OK')

else:
    pymsgbox.alert(text='Você não escolheu nenhuma opção', title='Erro', button='OK')