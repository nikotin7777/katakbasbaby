import os 
fail="tablichjo.bat"
for i in range(20):
    with open(fail,"w") as f:
        f.write("""@echo off
    start cmd.exe /k "color 4F""")
    os.system(fail)
    with open(fail,"w") as f:
        f.write("""@echo off   
    start cmd.exe /k "color 2F""")
    os.system(fail)
    with open(fail,"w") as f:
        f.write("""@echo off  
    start cmd.exe /k "color 1F""")
    os.system(fail)