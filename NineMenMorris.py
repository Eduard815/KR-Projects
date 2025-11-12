'''
Euristica folosita pentru algoritmul Nine Men Morris consta in alegerea:
1. numarului de mori deja formate
2. numarul de dubluri, dat prin pozitionarea a 2 piese alaturi de 1 spatiu prin ocuparea caruia se creeaza o moara
3. numarul de piese plasate
4. mobilitatea pieselor, prin capacitatea de a muta o piesa la pasul urmator

Ordinea de evaluare:
Numarul de mori create este cel mai important 
Dublurile sunt evaluate ca fiind mai importante decat piesele individuale
Mobilitatea reda posibilitatea existentei blocajelor
'''


# Morile ce se pot crea pe tabla
MORI = [
    (0, 1, 2), 
    (3, 4, 5), 
    (6, 7, 8),
    (9, 10, 11), 
    (12, 13, 14), 
    (15, 16, 17),
    (18, 19, 20), 
    (21, 22, 23),
    (0, 9, 21), 
    (3, 10, 18), 
    (6, 11, 15),
    (1, 4, 7), 
    (16, 19, 22), 
    (8, 12, 17),
    (5, 13, 20), 
    (2, 14, 23)
]

# Vecinii fiecarei pozitii
NEIGHBORS = {
    0: [1, 9], 
    1: [0, 2, 4], 
    2: [1, 14],
    3: [4, 10], 
    4: [1, 3, 5, 7], 
    5: [4, 13],
    6: [7, 11], 
    7: [4, 6, 8], 
    8: [7, 12],
    9: [0, 10, 21], 
    10: [3, 9, 11, 18], 
    11: [6, 10, 15],
    12: [8, 13, 17], 
    13: [5, 12, 14, 20], 
    14: [2, 13, 23],
    15: [11, 16], 
    16: [15, 17, 19], 
    17: [12, 16],
    18: [10, 19], 
    19: [16, 18, 20, 22], 
    20: [13, 19],
    21: [9, 22], 
    22: [19, 21, 23], 
    23: [14, 22]
}

class State:
    def __init__(self, board, pieces_left, turn):
        self.board = board          # tabla de joc
        self.pieces_left = pieces_left  # cate piese mai are fiecare de pus
        self.turn = turn            # 'x' sau '0'

    # Aflam in ce etapa a jocului suntem si returneaza mutarile posibile
    def moves(self):
        if self.pieces_left[0] > 0 or self.pieces_left[1] > 0:
            return self.place()
        if self.board.count(self.turn) > 3:
            return self.slide()
        return self.jump()

    # Mutari pentru etapa de plasare
    def place(self):
        results = []
        x_left, o_left = self.pieces_left
        for pos in range(24):
            if self.board[pos] == '':
                new_board = self.board[:]
                new_board[pos] = self.turn
                new_left = (x_left - 1, o_left) if self.turn == 'x' else (x_left, o_left - 1)
                new_state = State(new_board, new_left, '0' if self.turn == 'x' else 'x')
                if self.mill(new_board, pos):
                    results += self.capture(new_state)
                else:
                    results.append(new_state)
        return results

    # Mutari normale, cand jucatorul are mai mult de 3 piese
    def slide(self):
        results = []
        for pos in range(24):
            if self.board[pos] == self.turn:
                for neighbor in NEIGHBORS[pos]:
                    if self.board[neighbor] == '':
                        new_board = self.board[:]
                        new_board[pos], new_board[neighbor] = '', self.turn
                        new_state = State(new_board, self.pieces_left, '0' if self.turn == 'x' else 'x')
                        if self.mill(new_board, neighbor):
                            results += self.capture(new_state)
                        else:
                            results.append(new_state)
        return results

    # Mutari cu sarituri cand jucatorul are mai putin de 3 piese
    def jump(self):
        results = []
        for src in range(24):
            if self.board[src] == self.turn:
                for dst in range(24):
                    if self.board[dst] == '':
                        new_board = self.board[:]
                        new_board[src], new_board[dst] = '', self.turn
                        new_state = State(new_board, self.pieces_left, '0' if self.turn == 'x' else 'x')
                        if self.mill(new_board, dst):
                            results += self.capture(new_state)
                        else:
                            results.append(new_state)
        return results

    # Verifica daca s-a format o moara
    def mill(self, board, pos):
        for i, j, k in MORI:
            if pos in (i, j, k) and board[i] == board[j] == board[k] == self.turn:
                return True
        return False

    # Cand se formeaza o moara, capturarea unei piese adversare (ce nu se afla intr-o moara)
    def capture(self, state):
        opponent = '0' if self.turn == 'x' else 'x'
        captured = []
        for i in range(24):
            if state.board[i] == opponent and not self.mill(state.board, i):
                new_board = state.board[:]
                new_board[i] = ''
                captured.append(State(new_board, state.pieces_left, state.turn))
        return captured or [state]

    # Verificare finalizare joc
    def final(self, depth):
        return depth == 0 or self.board.count('x') < 3 or self.board.count('0') < 3

    # Euristica
    def score(self):
        x_pieces = self.board.count('x')
        o_pieces = self.board.count('0')

        x_mills = self.count_mills('x')
        o_mills = self.count_mills('0')

        x_doubles = self.count_doubles('x')
        o_doubles = self.count_doubles('0')

        x_mobility = self.count_moves('x')
        o_mobility = self.count_moves('0')

        return (
            100 * (x_mills - o_mills) +
            40 * (x_doubles - o_doubles) +
            15 * (x_pieces - o_pieces) +
            10 * (x_mobility - o_mobility)
        )

    # Mobilitatea pieselor
    def count_moves(self, symbol):
        total = 0
        for i in range(24):
            if self.board[i] == symbol:
                if self.pieces_left[0] > 0 or self.pieces_left[1] > 0:
                    continue
                if self.board.count(symbol) <= 3:
                    total += sum(1 for j in range(24) if self.board[j] == '')
                else:
                    total += sum(1 for j in NEIGHBORS[i] if self.board[j] == '')
        return total

    # Numarul de mori formate
    def count_mills(self, symbol):
        return sum(1 for i, j, k in MORI if self.board[i] == self.board[j] == self.board[k] == symbol)

    # Numarul de dubluri formate
    def count_doubles(self, symbol):
        return sum(1 for i, j, k in MORI if [self.board[x] for x in (i, j, k)].count(symbol) == 2 and [self.board[x] for x in (i, j, k)].count('') == 1)


# Minimax
def minimax(state, depth, maximizing):
    if state.final(depth):
        return state.score(), state.board
    possible_moves = state.moves()
    if not possible_moves:
        return state.score(), state.board
    if maximizing:
        best_val = float('-inf')
        best_board = None
        for new_state in possible_moves:
            val, _ = minimax(new_state, depth - 1, False)
            if val > best_val:
                best_val = val
                best_board = new_state.board
        return best_val, best_board
    else:
        best_val = float('inf')
        best_board = None
        for new_state in possible_moves:
            val, _ = minimax(new_state, depth - 1, True)
            if val < best_val:
                best_val = val
                best_board = new_state.board
        return best_val, best_board


# AlphaBeta
def alphabeta(state, depth, alpha, beta, maximizing):
    if state.final(depth):
        return state.score(), state.board
    possible_moves = state.moves()
    if not possible_moves:
        return state.score(), state.board
    best_board = None
    if maximizing:
        value = float('-inf')
        for new_state in possible_moves:
            new_val, _ = alphabeta(new_state, depth - 1, alpha, beta, False)
            if new_val > value:
                value = new_val
                best_board = new_state.board
            alpha = max(alpha, value)
            if beta <= alpha:
                break
        return value, best_board
    else:
        value = float('inf')
        for new_state in possible_moves:
            new_val, _ = alphabeta(new_state, depth - 1, alpha, beta, True)
            if new_val < value:
                value = new_val
                best_board = new_state.board
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value, best_board



initial_board = ['', '', '', '', '', 'x', '', '', '0', '', 'x', 'x', '0', 'x', '', '', '', '0', 'x', '0', 'x', '', '0', '']
piese_ramase = (3, 4)
adancime = 3

start_state = State(initial_board, piese_ramase, 'x')

val1, result_minimax = minimax(start_state, adancime, True)
print(result_minimax)

val2, result_alphabeta = alphabeta(start_state, adancime, float('-inf'), float('inf'), True)
print(result_alphabeta)



