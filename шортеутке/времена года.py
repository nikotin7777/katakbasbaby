month=input() 
month=month.capitalize()
if month=="june" or month== "Jule" or month== "August":
    print("это лето")
elif month=="September" or month=="October" or month=="November":
    print("это осень")
elif month=="December" or month=="January" or month=="February":
    print("это зима")
elif month=="April" or month=="March" or month=="May":
    print("это весна")
else:
    print("ошибка")