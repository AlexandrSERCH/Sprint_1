

def digit_root(num):

    num_array = [i for i in str(num)]

    first_sum_array = sum([int(i) for i in num_array])
    second_sum_array = sum([int(i) for i in str(first_sum_array)])
    three_sum_array = sum([int(i) for i in str(second_sum_array)])

    return second_sum_array if second_sum_array < 10 else three_sum_array


print(digit_root(4851)) # 9
print(digit_root(97569)) # 9
print(digit_root(889987)) # 4
print(digit_root(99999999)) # 4

