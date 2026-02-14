import webbrowser
import pyautogui
import time

def send_message():
    number = '+7 989 858-50-83'
    message = 'это сообщение отправлено кодом на питоне'
    webbrowser.open(f'https://web.whatsapp.com/send?phone={number}&text={message}')
    time.sleep(10)
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.hotkey('ctrl', 'w')



def main():
    send_message()


if __name__ == '__main__':
    main()
    