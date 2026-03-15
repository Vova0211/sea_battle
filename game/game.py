from os import system, name
from game.board import render_board, has_ships_left, create_board
from game.ships import random_place_fleet
from game.shots import ask_shot, appy_shot

def clear_screen() -> None:
    if name == 'nt':
        _ = system('cls')
    else:
        _ = system('clear')

def header(current_player: int) -> None:
    result = f'''========================
      ХОД ИГРОКА {current_player}
========================\n'''
    print(result)

def switch_player(current: int) -> int:
    opts = {1: 2, 2: 1}
    return opts[current]

def render_turn(my_board: list[list[str]], enemy_board: list[list[str]]) -> None:
    print('Ваше поле:')
    render_board(my_board, True)
    print('Поле противника:')
    render_board(enemy_board, False)

def select_boards(board1: list[list[str]], board2: list[list[str]], current: int) -> dict:
    my = 'my_board'
    enemy = 'enemy_board'
    boards = {}
    match current:
        case 1:
            boards[my] = board1
            boards[enemy] = board2
        case 2:
            boards[my] = board2
            boards[enemy] = board1
    return boards

def check_win(enemy_board: list[list[str]], player: int) -> bool:
    if has_ships_left(enemy_board):
        return True
    else:
        clear_screen()
        print(f'Игрок {player} победил!')
        return False

def pause(message: str = "Нажмите Enter, чтобы продолжить...") -> None:
    input(message)

def play_game() -> None:
    shot_results = {
        'miss': '\n❌ Промах',
        'hit': '\n🎯 Попадание',
        'repeat': '\n⚠ Вы уже стреляли в эту клетку'
    }
    board1 = random_place_fleet(create_board())
    board2 = random_place_fleet(create_board())
    current_player = 1
    while True:
        boards = select_boards(board1, board2, current_player)
        my_board, enemy_board = boards.values()

        clear_screen()
        header(current_player)
        render_turn(my_board, enemy_board)

        shot = ask_shot()
        result = appy_shot(enemy_board, shot)
        print(shot_results[result])
        if check_win(enemy_board, current_player): return
        current_player = switch_player(current_player)
        pause()