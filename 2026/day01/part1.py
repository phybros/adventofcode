import os

with open("input.txt", "r") as f:
    lines = f.read().splitlines()

    numbers = {}
    for line in lines:
        n = int(line)
        if n in numbers:
            numbers[n] += 1
        else:
            numbers[n] = 0

    sorted_numbers = dict(sorted(numbers.items(), key=lambda item: item[1], reverse=True))

    i = iter(sorted_numbers)
    result = next(i)
    result *= next(i)
    result *= next(i)

    print(result)
