import random , os , time
from nikiticko import random_choice 
from nikotinhik import chettam
mas = ['rock', 'paper', 'scissors']
comp_w, hum_w = 0, 0
comp_choise = random_choice(mas)
hum_choise = input()
chettam(comp_choise, hum_choise, comp_w, hum_w)

