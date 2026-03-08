number=int(input("Enter the number: "))
counteven=0
countodd=0
for i in range (number+1):
    if i%2==0:
        counteven=counteven+1
    else:
        countodd=countodd+1
print("There are ",counteven," even numbers,and",countodd,"odd numbers.")