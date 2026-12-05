from typing import List

def read_integers() -> List[int]:
    user_in = input()
    str_list = user_in.split(',')
    l = []
    for s in str_list:
        l.append(int(s))

    return l

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
