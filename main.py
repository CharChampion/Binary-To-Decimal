a = input("Enter your binary number: ")

something = 0

reverse_a = a[::-1]

for i in range(len(reverse_a)):
    digit = reverse_a[i]
    something += int(digit) * 2**i
    if i == (len(reverse_a) - 1):
        print(f"Your number will be {something}.")