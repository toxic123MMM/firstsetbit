n = int(input("Enter number: "))

if n == 0:
    print("Position of the first set bit: 0")
else:
    position = (n & -n).bit_length()
    print("Position of the first set bit:", position)
