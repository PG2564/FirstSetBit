
num = int(input("Enter a number: "))

first_set_bit = num & -num

print("Rightmost set bit value:", first_set_bit)
