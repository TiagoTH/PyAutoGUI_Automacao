import pyautogui
import time

pyautogui.PAUSE = 2
#pyautogui.press => Apertar 1 tecla
#pyautogui.click => CLicar com o mouse
#pyautogui.write => Escrever um texto
#pyautogui.hotkey("Ctrl",c"")

#Abrir o navegador (Edge)
pyautogui.press("win")

#Entrar no site que quero acessar
pyautogui.write("Edge")
pyautogui.press("enter")
pyautogui.write("https://digitalsenses.zsignage.com/content/")
pyautogui.press("enter")
time.sleep(5)
pyautogui.click(x=116, y=229)
time.sleep(3)
pyautogui.click(x=899, y=148)
pyautogui.click(x=847, y=281)
pyautogui.click(x=755, y=252)
pyautogui.click(x=836, y=298)