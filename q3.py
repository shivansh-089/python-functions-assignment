n=int(input("Enter a number: "))
def number(n):
    if n%2==0:
        return "Even"
    else:
        return "Odd"
print("Number is",number(n))