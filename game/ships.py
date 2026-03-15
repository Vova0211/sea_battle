from game.constants import BOARD_SIZE, EMPTY, FLEET, SHIP_LETTER
from random import choice, randint

def _ship_cells(start: tuple[int, int], length: int, horizontal: bool) -> list[tuple[int, int]]:
    row, col = start
    ship_gen = {
        True: [(row, col + i) for i in range(length)],
        False: [(row + i, col) for i in range(length)]
    }
    return ship_gen[horizontal]

def _check_neighbours(board: list[list[str]], cell: tuple[int, int]) -> bool:
    neighbors = (-1, 0, 1)
    x, y = cell
    for dx in neighbors:
        for dy in neighbors:
            nx = x + dx
            ny = y + dy
            try:
                if (nx in range(BOARD_SIZE) and ny in range(BOARD_SIZE)) and board[nx][ny] != EMPTY:
                    return False
            except IndexError:
                print('ERROR')
                print(nx, ny)
    return True

def _can_place(board: list[list[str]], cells: list[tuple[int, int]]) -> bool:
    for cell in cells:
        x, y = cell
        if x not in range(BOARD_SIZE) or y not in range(BOARD_SIZE):
            return False
        if not _check_neighbours(board, cell):
            return False
    return True

def _place_ship(board: list[list[str]], cells: list[tuple[int, int]]) -> None:
    for cell in cells:
        x, y = cell
        board[x][y] = SHIP_LETTER

def random_place_fleet(board: list[list[str]]) -> list[list[str]]:
    while True:
        board_backup = [row.copy() for row in board]
        ok = True
        for ship_len in FLEET:
            placed = False
            for _ in range(300):
                horizontal = choice([True, False])
                start = (randint(0, BOARD_SIZE - 1), randint(0, BOARD_SIZE - 1))
                ship_cells = _ship_cells(start, ship_len, horizontal)

                if _can_place(board_backup, ship_cells):
                    _place_ship(board_backup, ship_cells)
                    placed = True
                    break
            if not placed:
                ok = False
                break
        if not ok: continue
        return board_backup
