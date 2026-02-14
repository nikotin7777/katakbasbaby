macc=["кофе","чай","виски","липтон"]
def draw_whiskey_glass():
    print("     SSSS ")
    print("   S      S")
    print("  S        S")
    print("  |        |")
    print("  |        |")
    print("  |________|")
    
def draw_lipton_bottle():
    print("      ||||||")
    print("      ||||||")
    print("      ||||||")
    print("     ||||||||")
    print("   |||      |||")
    print("   ||| LIPTON |||")
    print("   |||        |||")
    print("   |||        |||")
    print("   |||        |||")
    print("   |||        |||")
    print("   |____________|")

def draw_coffee_cup():
    print("    ( (")
    print("     ) )")
    print("  ........")
    print("  |      |]")
    print("  \\      /")
    print("   `----'")
    
def draw_tea_cup():
    print("         (  )   (   )  )")
    print("          ) (   )  (  (")
    print("          ( )  (    ) )")
    print("          _____________")
    print("         <_____________> ___")
    print("         |             |/ _ \\")
    print("         |               | | |")
    print("         |               |_| |")
    print("      ___|             |\\___/")
    print("     /    \\___________/    \\")
    print("     \\_____________________/")
print("добро пожаловать в виртуальный бар,Как твое имя?")
name=input()
print("Привет",name,"Как твои дела")
d=input()
print("Хорошо у нас есть",macc)
z=input("Что будете заказывать")
if z=="чай":
    print("Вот ваш чай")
    draw_tea_cup()
elif z=="кофе":
    print("Вот ваше кофе")
    draw_coffee_cup()
elif z=="виски":
    print("вот ваше виски")
    draw_whiskey_glass()
elif z=="липтон":
    print("вот ваш липтон")
    draw_lipton_bottle()