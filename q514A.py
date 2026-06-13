from typing import List

def find_min_positive_number(digits: List[int]) -> int:
    for i,digit in enumerate(digits):
        if i==0 and digit==9:
            continue
        else:
            digits[i]=min(digit,abs(9-digit))
    return int(''.join(map(str, digits)))
        


def find_digits(n) -> List[int]:
    digits=[]
    while n>0:
        digits.append(n%10)
        n//=10
    
    return digits[::-1]

def main():
    n=int(input(''))
    digits=find_digits(n)
    #print(f'Digits of {n}: {digits}')
    min_positive_number= find_min_positive_number(digits)
    #print(f'Minimum positive number: {min_positive_number}')
    print(min_positive_number)

if __name__=="__main__":
    main()