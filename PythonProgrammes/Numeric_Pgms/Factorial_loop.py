num = int(input("Enter a no: "))
if num < 0:
    print("The factorial of negative no doesn't exists")
elif num == 0 or num == 1:
    print("The factorial of 0 or 1 is = 1 ")
else:
    for i in range(1,num+1):
        fact = 1
        fact = fact * i
    print(f"The factorial of {num} is {fact}")
    print("The factorial of {} is {}".format(num,fact))



