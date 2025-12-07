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

    add_water_count = int(lines[0])
    # print(add_water_count)
    for i in range(1, add_water_count + 1):
        t_i_data = lines[i].split()
        T_i = int(t_i_data[0])
        V_i = int(t_i_data[1])
        # print(T_i, V_i)
        leakage_time = T_i - last_time #сколько времени утекала вода

        #вода текла пока не закончилась или не нальем еще
        if water > leakage_time:
            water -= leakage_time
        else:
            water = 0

        water += V_i #долил воды

        last_time = T_i

    ostatok = water
    return ostatok

otvet1 = humidifier(input_str1)
print(otvet1)

otvet2 = humidifier(input_str2)
print(otvet2)

otvet3 = humidifier(input_str3)
print(otvet3)