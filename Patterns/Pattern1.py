# Python Solution
def main():
    n = 5
    for i in range(n):
        print("* " * (i + 1))

    for i in reversed(range(5)):
        for j in (range(i)):
            print("*" , end=" ")
        print()

if __name__ == "__main__":
    main()