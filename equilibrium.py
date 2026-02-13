def calc ( n, arr):
    x=y=z=0

    for i in range(n):
        x+=arr[i][0]
        y+=arr[i][1]
        z+=arr[i][2]
        
        
    if x!=0 or y!=0 or z!=0:
        return "NO"
    return "YES"    
         



if __name__ == "__main__":
    n = int(input())
    arr=[]
    for i in range(n):
        row = list(map(int, input().split()))
        arr.append(row)
    result = calc(n, arr)
    print(result)