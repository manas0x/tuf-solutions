# Python Solution
def main():
    n = 5
    for i in reversed(range(n)):
        for j in range(1,i+2):
            print(j , end="")
        print()

if __name__ == "__main__":
    main()