def main():
    n = 1

    while (n != 11):
        print(" " * ((9 - n)//2) , end="")
        print("*" * n)
        n+=2
    n-=2
    while (n != -1):
        print(" " * ((9 - n)//2) , end="")
        print("*" * n)
        n-=2
if __name__ == "__main__":
    main()