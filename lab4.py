#star rectangle
def star_rectangle(n):
    result = ""
    row = 1
    while row <= n:
        if row == 1 or row == n:
            result += '*' * n + '\n'
        else:
            result += '*' + ' ' * (n - 2) + '*' + '\n'
        row += 1
    return result.strip()

# number string
def number_string(n):
    result = ""
    row = 1
    while row <= n:
        number = 1
        line = ""
        while number <= row:
            line += str(number)
            number += 1
        result += line + '\n'
        row += 1
    return result.strip()

# number sum
def sum_of_numbers(n):
    total = 0
    count = 1
    while count <= n:
        total += count
        count += 1
    return total

# star pyramid
def star_pyramid(n):
    result = ""
    row = 1
    while row <= n:
        spaces = ' ' * (n - row)
        stars = '*' * (2 * row - 1)
        line = spaces + stars
        result += line
        if row != n:
            result += '\n'
        row += 1
    return result

if __name__== '__main__':
    n= int(input("Enter a number: "))
    star_rectangle(n)
    number_string(n)
    sum_of_numbers(n)
    star_pyramid(n)
    print(star_rectangle(n))
    print(number_string(n))
    print("Sum:")
    print(sum_of_numbers(n))
    print(star_pyramid(n))
