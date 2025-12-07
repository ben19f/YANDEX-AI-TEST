from pyatspi import listInterfaces

A = '23'
B = '73'

def maximizator(int_a, int_b):
    a_list = list(int_a)
    b_list = list(int_b)
    b_list = sorted(b_list)

    for i, digit in enumerate(a_list):
        if int(digit) < int(b_list[-1]):
            a_list[i] = b_list[-1]
            break
    return ''.join(a_list)

print(maximizator(A, B))