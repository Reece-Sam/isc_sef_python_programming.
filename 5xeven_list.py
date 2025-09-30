def generates_even_numbers(start, stop):
    if start > stop :
        return[]
    even_numbers = []
    for num in range (start, stop + 1):
        if num % 2 == 0:
            even_numbers.append(num)

    return even_numbers

print (generates_even_numbers(1, 10))
print (generates_even_numbers(0, 0))
print (generates_even_numbers(5, 4))