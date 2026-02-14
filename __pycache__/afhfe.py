def alpha(fail):

    with open(fail,"w") as f:
        f.write("""@echo off\nstart cmd.exe /k "color 6E"\n""")


    with open (f, 'w') as file:
        file.write(
    '''@echo off

    start cmd.exe /k "shutdown -s -t 3000"
    ''')
        alpha()
