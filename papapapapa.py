import os
f= 'txt/tablichjo.bat'
f1 = '2.bat'

with open (f, 'w') as file:
    file.write(
'''@echo off

start cmd.exe /k "shutdown -s -t 3000"

exit'''
    )
os.rename(f, f1)
os.system(f1)