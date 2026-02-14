import subprocess
import time
import pyautogui
import pygetwindow as gw

fail = "tablichjo.bat"

bat_script = """@echo off
:start
start cmd.exe /k "color 4F"
timeout /t 1 /nobreak >nul
start cmd.exe /k "color 2F"
timeout /t 1 /nobreak >nul
start cmd.exe /k "color 1F"
timeout /t 1 /nobreak >nul
goto start
"""

# Создаем .bat файл
with open(fail, "w") as f:
    f.write(bat_script)

# Запускаем его
subprocess.Popen(fail, shell=True)

# Даем время окну появиться
time.sleep(2)

# Получаем список всех окон с названием "Командная строка"
cmd_windows = [win for win in gw.getWindowsWithTitle("Командная строка")]

# Разворачиваем каждое найденное окно
for win in cmd_windows:
    win.maximize()  # Разворачивает окно
    time.sleep(0.5)  # Немного ждем перед нажатием F11
    pyautogui.press("f11")  # Переключаем в полноэкранный режим

print("Все окна CMD запущены в полноэкранном режиме.")