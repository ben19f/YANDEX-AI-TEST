input_str1= str('4\n'
                '1 3\n'
                '3 1\n'
                '4 4\n'
                '7 1')

input_str2= str('3\n'
                '1 8\n'
                '10 11\n'
                '21 5')

input_str3= str('10\n'
                '2 1\n'
                '22 10\n'
                '26 17\n'
                '29 2\n'
                '45 20\n'
                '47 32\n'
                '72 12\n'
                '75 1\n'
                '81 31\n'
                '97 7')

# print(input_str1)

def humidifier(water_in):
    water = 0
    last_time = 0

    lines = water_in.strip().split('\n')
    return lines

otvet = humidifier(input_str1)
print(otvet)