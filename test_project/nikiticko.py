import random 
def random_choice (mas):
    comp_choise = random.choice(mas)

    return(comp_choise)


def main():
    a = random_choice(['rock', 'paper', 'scissors'])
    print (a)


if __name__ == '__main__':
    main()