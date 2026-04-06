from rich import print
from rich.panel import Panel
from rich.console import Console

board = ["1","2","3","4","5","6","7","8","9"]
console = Console()


def Playingboard():
    display = []
    for cell in board:
        if cell == "X" or cell == "O":
            display.append(cell)
        else:
            display.append(" ")
    console.print(f"""
                  {display[0]} | {display[1]} | {display[2]}
                 ---+---+---
                  {display[3]} | {display[4]} | {display[5]}
                 ---+---+---
                  {display[6]} | {display[7]} | {display[8]}""")

def player1(plyr1_move,plyr1_symbol):
    if board[int(plyr1_move)-1] == "O" or board[int(plyr1_move)-1] == "X":
        console.print("Already Taken!",style="bold red")
        return False
    
    board[int(plyr1_move)-1] = plyr1_symbol
    Playingboard()
    return True
            
    
def player2(plyr2_move,plyr2_symbol):
    if board[int(plyr2_move)-1] == "O" or board[int(plyr2_move)-1] == "X":
        console.print("Already Taken!",style="bold red")
        return False
    
    board[int(plyr2_move)-1] = plyr2_symbol
    Playingboard()
    return True


def patterns(symbol):
    winning_pattern = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for pattern in winning_pattern:
        if board[pattern[0]] == symbol and board[pattern[1]] == symbol and board[pattern[2]] == symbol :
            print(Panel("GAME OVER!🎮", style="bold purple",padding=(1, 10)))
            return True
    return False


print(Panel("Welcome To Tic Tac Toe", style="bold green",padding=(1, 10)))
print("Current Board")

console.print(f"""
 {board[0]} | {board[1]} | {board[2]}
---+---+---
 {board[3]} | {board[4]} | {board[5]}
---+---+---
 {board[6]} | {board[7]} | {board[8]}""")

player1_symbol = ""
player2_symbol = ""
while True:
    symbol = input("Choose X or O :").upper()
    if symbol == "X":
        player1_symbol=symbol
        player2_symbol="O"
        break
    if symbol == "O":
        player1_symbol=symbol
        player2_symbol="X"
        break
    else:
        console.print("Invalid Symbol!",style="bold red")



chance=0
while True:
#FIRST WIN

    player1_chance = input("PLAYER1\nChoose any number to play(1-9):")
    if not player1_chance.isdigit() or int(player1_chance) not in range(1,10):
        console.print("[bold red]Invalid Input! Choose 1-9[/bold red]")
        continue
    
    if player1(player1_chance,player1_symbol):
        chance+=1
    else:
        continue

    if patterns(player1_symbol) is True:
        console.print("PLAYER1 WINS",style="bold green")
        break

#DRAW
    if chance == 9:
        print(Panel("DRAW🟡", style="bold yellow",padding=(1, 10)))
        break

#SECOND WIN
    while True:
        player2_chance = input("PLAYER2\nChoose any number to play(1-9):")
        while True:
            if player2_chance.isdigit() and int(player2_chance) in range(1,10):
                    break
            if not player2_chance.isdigit() or int(player2_chance) not in range(1,10):
                console.print("[bold red]Invalid Input! Choose 1-9[/bold red]")
                player2_chance = input("PLAYER2\nChoose any number to play(1-9):")
                
        if player2(player2_chance,player2_symbol):
            chance+=1
            break
        else:
            continue
    if patterns(player2_symbol) is True:
        console.print("PLAYER2 WINS",style="bold blue") 
        break
        

