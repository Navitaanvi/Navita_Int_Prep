def swap_numbers(a,b):
    a,b=b,a
    return a,b

a = int(input("Enter 1st no: "))
b = int(input("Enter 2nd no: "))

a,b = swap_numbers(a,b)
print("1st no.",a)
print("2nd no.",b)
