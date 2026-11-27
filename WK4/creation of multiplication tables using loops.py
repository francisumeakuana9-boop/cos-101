whole_number=int(input(" enter whole_number from 1 to 13: "))
print(f"multiplication table {whole_number}")
print("======================================")
for multiplier in range(1,13):
    result=whole_number*multiplier
    print(f"{ whole_number}*{multiplier}={result}")
