

def main():
    n=int(input())
    val=0
    for i in range(n):
        command=input()
        if command=="++X" or command=="X++":
            val+=1
        elif command=="--X" or command=="X--":
            val-=1
    print(val)

if __name__=="__main__":
    main()

        