def binary_count(display_value):
    display=[]
    while display_value>0:
        display.append(display_value%2)
        display_value=display_value//2
    return sum(display)

num= int(input("Input a number to know how many 1's it has in binary: "))
print(binary_count(num))