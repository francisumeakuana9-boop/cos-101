# to calculate the sum of series
end_number=int(input("enter positive whole number: "))
if end_number <1:
 print("invalid input.Enter a number that is greater than or equals to on 1.")
else:
    total=0
for number in range (1,end_number +1):
    total+=number
    print(f"THE SUM from 1 to {end_number} is {total}.")
                     
