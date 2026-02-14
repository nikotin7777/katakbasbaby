def a(x):
    if x % 2 == 0:
        return True
    else:
        return False

def main():
    if a(7):
        print("+")
    else:
        print("-")

if __name__ == '__main__':
    main()