import random

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_winner = None

    def print_board(self):
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def make_move(self, square, letter):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        row_ind = square // 3
        row = self.board[row_ind*3:(row_ind+1)*3]
        if all(s == letter for s in row):
            return True

        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all(s == letter for s in column):
            return True

        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all(s == letter for s in diagonal1):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all(s == letter for s in diagonal2):
                return True

        return False


class RuleBasedAgent:
    def __init__(self, letter):
        self.letter = letter

    def get_move(self, game):
        opponent = 'O' if self.letter == 'X' else 'X'

        for move in game.available_moves():
            game.board[move] = self.letter
            if game.winner(move, self.letter):
                game.board[move] = ' '
                return move
            game.board[move] = ' '

        for move in game.available_moves():
            game.board[move] = opponent
            if game.winner(move, opponent):
                game.board[move] = ' '
                return move
            game.board[move] = ' '

        if 4 in game.available_moves():
            return 4
        
        corners = [i for i in [0, 2, 6, 8] if i in game.available_moves()]
        if corners:
            return random.choice(corners)

        edges = [i for i in [1, 3, 5, 7] if i in game.available_moves()]
        if edges:
            return random.choice(edges)


def play_game():
    game = TicTacToe()
    agent = RuleBasedAgent('X')
    random_player = 'O'
    current_letter = 'X'

    while ' ' in game.board:
        if current_letter == 'X':
            square = agent.get_move(game)
        else:
            square = random.choice(game.available_moves())

        game.make_move(square, current_letter)
        if game.current_winner:
            game.print_board()
            print(f"Player {current_letter} wins!")
            return current_letter

        current_letter = 'O' if current_letter == 'X' else 'X'

    game.print_board()
    print("It's a draw!")
    return 'Draw'

results = {'X': 0, 'O': 0, 'Draw': 0}
for i in range(20):
    print(f"\nGame {i+1}")
    result = play_game()
    results[result] += 1

print("\n--- Agent Performance Summary ---")
print(results)
