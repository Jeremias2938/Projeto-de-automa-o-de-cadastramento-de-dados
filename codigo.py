# Por favor leia o readme!      


# biblioteca = pacotes de códigos

import pyautogui
import time

pyautogui.PAUSE = 0.5

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto
# pyautogui.press -> aperta um tecla
# pyautogui.hotkey -> aperta um atalho 

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1 entrar no sistema da empresa
# abrir o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
#fazer uma pausa maior pro site carregar
time.sleep(5)

# Passo 2 fazer login
# clicar no campo email
pyautogui.click(x=840, y=319)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write('12345678')
pyautogui.press('tab')
pyautogui.press('enter')
#fazer uma pausa maior pro site carregar
time.sleep(5)

#Passo 3 Abrir a base de dados(importar o arquivo)
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    #Passo 4 Cadastrar 1 produto
    # codigo
    pyautogui.click(x=840, y=235)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")  

    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    # preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
        pyautogui.press("tab")

    # enviar
    pyautogui.press("enter")

    # voltar para o inicio da tela
    pyautogui.scroll('5000')

#Passo 5 Repetir o passo 4 até acabar a lista de produtos
    