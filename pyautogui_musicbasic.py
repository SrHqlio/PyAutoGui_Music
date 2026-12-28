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
        default=''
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
    else:
        pymsgbox.alert(
            text='Você não digitou nenhuma música.',
            title='Erro',
            button='OK'
        )

elif acao == "escuta":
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

else:
    pymsgbox.alert(
        text='Você não escolheu nenhuma opção.',
        title='Erro',
        button='OK'
    )
