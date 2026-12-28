import pyautogui
import time
import pymsgbox
import pyperclip

from config import PASTA_MUSICAS


# Pergunta ao usuário
acao = pymsgbox.confirm(
    text='Você quer escutar uma música? Ou adicionar música?',
    title='Pergunta',
    buttons=['escuta', 'adiciona']
)

if acao == "adiciona":
    pergunta = pymsgbox.prompt(
        text='Qual música você quer escutar?',
        title='Pergunta',
        default='Digite o nome da música'
    )

    if pergunta:
        # Abre o Terminal
        time.sleep(1)
        pyautogui.hotkey('win', 'x')
        time.sleep(1)
        pyautogui.press('i')
        time.sleep(2)

        # Converte e salva o áudio como MP3
        modelo_saida = PASTA_MUSICAS / "%(title)s.%(ext)s"
        arquivo = f'''python -m yt_dlp -x --audio-format mp3 --extractor-args "youtube:player_client=android,web" -o "{modelo_saida}" "ytsearch1:{pergunta}"'''
        pyperclip.copy(arquivo)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')

        pymsgbox.alert(
            text='A música deve estar baixando. Espere o processo terminar antes de fechar o Terminal.',
            title='Download iniciado',
            button='OK'
        )
    else:
        pymsgbox.alert(
            text='Você não digitou nenhuma música.',
            title='Erro',
            button='OK'
        )

elif acao == "escuta":
    mpc = pymsgbox.confirm(
        text='Você tem MPC?',
        title='Pergunta',
        buttons=['Tenho', 'Não tenho']
    )

    if mpc == 'Tenho':
        # Abre o MPC
        time.sleep(1)
        pyautogui.hotkey('win')
        time.sleep(1)
        pyautogui.write('mpc')
        pyautogui.press('enter')
        time.sleep(3)

        # Abre a pasta de músicas no MPC
        pyautogui.hotkey('ctrl', 'q')
        time.sleep(5)
        pyautogui.hotkey('ctrl', 'l')
        pyautogui.hotkey('delete')
        time.sleep(1)
        pyautogui.write(str(PASTA_MUSICAS))
        pyautogui.press('enter')
        time.sleep(2)

        # Seleciona a primeira música
        for _ in range(5):
            pyautogui.press('tab')
        time.sleep(1)
        pyautogui.press('space')
        pyautogui.press('enter')
        time.sleep(1)

        # Controles de reprodução
        while True:
            passa = pymsgbox.confirm(
                text='O que você deseja fazer?',
                title='Reprodução',
                buttons=[
                    'Passar para cima',
                    'Pausa',
                    'Fecha Aba',
                    'Passar para baixo'
                ]
            )

            if passa == 'Passar para cima':
                pyautogui.press('pageup')
            elif passa == 'Passar para baixo':
                pyautogui.press('pagedown')
            elif passa == 'Pausa':
                pyautogui.press('space')
            elif passa == 'Fecha Aba':
                pyautogui.hotkey('alt', 'f4')
                break
            else:
                break

            time.sleep(1)

    elif mpc == 'Não tenho':
        # Abre a pasta de músicas no Explorador de Arquivos
        time.sleep(1)
        pyautogui.hotkey('win', 'e')
        time.sleep(1)
        pyperclip.copy(str(PASTA_MUSICAS))
        pyautogui.hotkey('ctrl', 'l')
        time.sleep(1)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')
        time.sleep(1)

        pymsgbox.alert(
            text='Agora escolha a música que deseja escutar e aperte ENTER.',
            title='Pergunta',
            button='OK'
        )

else:
    pymsgbox.alert(
        text='Você não escolheu nenhuma opção.',
        title='Erro',
        button='OK'
    )
