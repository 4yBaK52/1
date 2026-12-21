n = int(input("Введите нечётное число n: "))
matrix = [[0] * n for _ in range(n)]

r = c = n // 2
matrix[r][c] = 1

# Направления по часовой стрелке: вправо, вниз, влево, вверх
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
dir_idx = 0
step_len = 1
num = 2

while num <= n * n:
    for _ in range(2):
        dr, dc = directions[dir_idx]
        for _ in range(step_len):
            if num > n * n:
                break
            r += dr
            c += dc
            matrix[r][c] = num
            num += 1
        dir_idx = (dir_idx + 1) % 4
    step_len += 1

width = len(str(n * n))
for row in matrix:
    print(" ".join(f"{val:>{width}}" for val in row))
