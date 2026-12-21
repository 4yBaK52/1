import random

def print_field(field):
    print("   0  1  2")
    for idx, row in enumerate(field):
        display_row = [cell if cell != ' ' else '_' for cell in row]
        print(f"{idx}  {'  '.join(display_row)}")

def check_win(field, player):
    for i in range(3):
        if all(field[i][j] == player for j in range(3)):
            return True
        if all(field[j][i] == player for j in range(3)):
            return True
    if all(field[i][i] == player for i in range(3)):
        return True
    if all(field[i][2 - i] == player for i in range(3)):
        return True
    return False

def check_draw(field):
    return all(cell != ' ' for row in field for cell in row)

field = [[' ', ' ', ' '],
         [' ', ' ', ' '],
         [' ', ' ', ' ']]

mode = input("Выберите режим (1 - два игрока, 2 - против компьютера): ")
current_player = 'X'

while True:
    print()
    print_field(field)
    
    if mode == "2" and current_player == 'O':
        empty_cells = [(r, c) for r in range(3) for c in range(3) if field[r][c] == ' ']
        row, col = random.choice(empty_cells)
        print(f"\nХод компьютера (O): {row},{col}")
    else:
        try:
            coords = input(f"\nХод игрока {current_player} (строка,столбец): ")
            row, col = map(int, coords.split(','))
            if not (0 <= row <= 2 and 0 <= col <= 2):
                print("Координаты должны быть от 0 до 2!")
                continue
            if field[row][col] != ' ':
                print("Эта клетка уже занята!")
                continue
        except ValueError:
            print("Неверный формат! Введите два числа через запятую, например: 1,1")
            continue

    field[row][col] = current_player

    if check_win(field, current_player):
        print()
        print_field(field)
        print(f"\nПобедил игрок {current_player}!")
        break

    if check_draw(field):
        print()
        print_field(field)
        print("\nНичья!")
        break

    current_player = 'O' if current_player == 'X' else 'X'
