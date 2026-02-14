import time, os
seconds,minutes,hours = 0,0,0
while True: 
    
    if seconds == 60:
        seconds = 0
        minutes+=1
    if minutes == 60:
        minutes = 0
        hours+=1
    if hours > 0:
        print(f"{'hours'} : {hours:02}    {'minutes'} : {minutes:02}    {'seconds'} : {seconds:02}") 
          
    elif minutes > 0:
        print(f"{'minutes'} : {minutes:02}    {'seconds'} : {seconds:02}")
    else: 
        print(f"{'seconds'} : {seconds:02}",sep='',end='\r')
        time.sleep (0.1)
        os.system('cls||clear')
    seconds+=1