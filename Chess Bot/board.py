import chess
import chess.pgn
import chess.engine

board = chess.Board() # Initialize a chess board

# Function to display the board
def display_board(board):
    print(board)

# Example usage:
display_board(board)

# Function to make a move
def make_move(move_str):
    try:
        move = chess.Move.from_uci(move_str)
        if move in board.legal_moves:
            board.push(move)
        else:
            print("Illegal move")
            make_move(input("Enter a legal move: "))
    except ValueError:
        print("Invalid move format")
        make_move(input("Enter a valid move: "))

# Function for the bot to make a move
def bot_move():
    with chess.engine.SimpleEngine.popen_uci(
        r"C:\Users\chrit\Downloads\Chess Bot\stockfish\stockfish-windows-x86-64-avx2.exe"
    ) as engine:
        result = engine.play(board, chess.engine.Limit(time=2.0))
        board.push(result.move)
        print(f"Bot played: {result.move}")

while not board.is_game_over():  # Loop until the game is over
    # Player makes a move
    move = input("Enter your move (e.g., e2e4): ")
    make_move(move)
    display_board(board)
    # Check for Checkmate or draw
    if board.is_checkmate():
        print("Checkmate! Bot wins!")
        break
    elif board.is_stalemate():
        print("Stalemate! It's a draw!")
        break
    # Bot makes a move
    bot_move()
    display_board(board)
    # Check for Checkmate or draw
    if board.is_checkmate():
        print("Checkmate! Bot wins!")
        break
    elif board.is_stalemate():
        print("Stalemate! It's a draw!")
        break
    

