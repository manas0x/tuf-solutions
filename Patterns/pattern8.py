def main():
    n = 9
    m = 0
    while( n > 0):
        for i in range(m):
            print(" ",end="")
        for i in range(n):
            print("*" ,end="")
        print()
        n-=2
        m += 1

if __name__ == "__main__":
    main()