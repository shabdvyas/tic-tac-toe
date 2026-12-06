"""Tic Tac Toe — by Shabd Vyas."""
import random

def draw(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6: print("-" * 9)

def winner(board):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in lines:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

def play():
    board = [" "] * 9
    print("You are X. Positions 1-9.")
    while True:
        draw(board)
        move = int(input("Your move (1-9): ")) - 1
        if board[move] != " ": print("Taken!"); continue
        board[move] = "X"
        if winner(board) == "X": draw(board); print("You win!"); return
        if " " not in board: draw(board); print("Draw!"); return
        empty = [i for i, v in enumerate(board) if v == " "]
        board[random.choice(empty)] = "O"
        if winner(board) == "O": draw(board); print("Computer wins!"); return

if __name__ == "__main__":
    play()
