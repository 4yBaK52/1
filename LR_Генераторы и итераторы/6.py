def flat_gen(nested_list):
    for sublist in nested_list:
        yield from sublist


flat_generator = flat_gen

matrix = [,
 ,
    [6, 7, 8, 9]
]

for num in flat_generator(matrix):
    print(num, end=" ")
