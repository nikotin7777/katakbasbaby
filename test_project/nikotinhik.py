def chettam(comp, hum, comp_w, hum_w):
    if (comp == 'scissors' and hum == 'rock') or (comp == 'paper' and hum == 'scissors') or (comp == 'rock' and hum == 'paper'):
        print ('hum win')
        hum_w += 1
    elif (comp == 'scissors' and hum == 'paper') or (comp == 'paper' and hum == 'rock') or (comp == 'rock' and hum == 'paper'):
        comp_w += 1
        print ('comp win')
    elif (comp == hum):
        print('nichia')