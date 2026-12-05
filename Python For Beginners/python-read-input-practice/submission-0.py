def add_two_numbers() -> int:
    user_in = input()
    str_list = user_in.split(",")
    sum = 0
    for s in str_list:
        sum += int(s)

    return sum



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
