from game.constants import BOARD_SIZE, MISS, HIT

def parse_shot(text: str) -> tuple[int, int] | None:
    letter = text[0].upper()
    number_raw = text[1:]
    if not number_raw.isdigit():
        return None
    number = int(number_raw) - 1
    index = ord(letter) - ord('A')
    board_range = range(BOARD_SIZE)
    if number not in board_range or index not in board_range:
        return None

    return (number, index)

def ask_shot() -> tuple[int, int] | None:
    while True:
        answer = input('Сделайте ход (например a5): ')
        parsed_shot = parse_shot(answer)
        if type(parsed_shot) == tuple:
            return parsed_shot
        else:
            print('Значение должно быть валидным!')


def appy_shot(board: list[list[str]], shot: tuple[int, int]) -> str:
    x, y = shot
    match board[x][y]:
        case '.':
            board[x][y] = MISS
            return 'miss'
        case 'S':
            board[x][y] = HIT
            return 'hit'
        case _:
            return 'repeat'
