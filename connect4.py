# INIT grid

grid = []
for _ in range(6):
    grid.append([' '] * 7)

display = []
for r in range(5):
    display.append(grid[r])
display.append(list(map(str, [1, 2, 3, 4, 5, 6, 7])))

print('\nWelcome to Connect 4!\n')

for r in range(len(display)):
    display[r] = '|' + '|'.join(display[r]) + '|'
    print(display[r])

# FUNCTIONS

def display_grid(current_grid):
    display = []
    for r in range(6):
        display.append(current_grid[r])

    print('\n')
    for r in range(len(display)):
        print('|' + '|'.join(display[r]) + '|')


def drop_counter(x):
    if grid[0][x-1] != ' ':
        return 'False'

    for r in range(5, -1, -1):
        if grid[r][x-1] == ' ':
            return r


def check(cellsFilled, grid):
    if cellsFilled < 7:
        return False

    # VERTICAL

    for r in range(5, 2, -1):
        for c in range(7):
            cell = grid[r][c]
            if cell == grid[r-1][c] and cell == grid[r-2][c] and cell == grid[r-3][c] and cell != ' ':
                return True

    # HORIZONTAL

    for r in range(5, -1, -1):
        for c in range(3):
            cell = grid[r][c]
            if cell == grid[r][c+1] and cell == grid[r][c+2] and cell == grid[r][c+3] and cell != ' ':
                return True

    # NE DIAGONAL
    for r in range(5, 2, -1):
        for c in range(4):
            cell = grid[r][c]
            if cell == grid[r-1][c+1] and cell == grid[r-2][c+2] and cell == grid[r-3][c+3] and cell != ' ':
                return True

    # SE DIAGONAL
    for r in range(2, -1, -1):
        for c in range(4):
            cell = grid[r][c]
            if cell == grid[r+1][c+1] and cell == grid[r+2][c+2] and cell == grid[r+3][c+3] and cell != ' ':
                return True

    return False


def play(cellsFilled=0, turn=2):
    current_turn = 3 - turn
    cellsFilled_ = cellsFilled

    while cellsFilled_ < 42:
        x = int(input())
        if drop_counter(x) != 'False':
            if current_turn == 1:
                grid[drop_counter(x)][x-1] = 'O'
            else:
                grid[drop_counter(x)][x-1] = 'X'
            break

        else:
            while drop_counter(x) == 'False':
                print('Column full. Try again.')
                x = int(input())
                if drop_counter(x):
                    if current_turn == 1:
                        grid[drop_counter(x)][x-1] = 'O'
                    else:
                        grid[drop_counter(x)][x-1] = 'X'
                    break

    display_grid(grid)
    cellsFilled_ += 1

    if not check(cellsFilled_, grid):
        play(cellsFilled_, current_turn)

    else:
        print(f'Player {current_turn} wins!')


play()
