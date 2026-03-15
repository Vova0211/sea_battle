from game.constants import BOARD_SIZE, SHIP_LETTER, EMPTY

def create_board() -> list[list[str]]:
    one_str = [EMPTY for _ in range(BOARD_SIZE)]
    return [one_str for _ in range(BOARD_SIZE)]


def render_board(board: list[list[str]], show_ships: bool = True) -> None:
    letters = ' ' * 4
    for i in range(ord('A'), ord('J') + 1):
        letters += ' ' + chr(i)
    print(letters)
    for i in range(len(board)):
        one_str = board[i] if show_ships else map(lambda x: EMPTY if x == SHIP_LETTER else x, board[i])
        print(f'{i + 1:2} | {' '.join(one_str)}')
    print()


def has_ships_left(board: list[list[str]]) -> bool:
    for row in board:
        if SHIP_LETTER in row:
            return True
    return False