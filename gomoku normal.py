from cmu_graphics import * 
import math
import random 
#import os

#from PIL import Image


#notes - I wish I could have gotten the idle animations to work but as you can
#see from the commented out portions the cat animations did not like CMU
#graphics ;-;

######################cats######################################################
#def loadWhiteCatIdleAnimations(app):
   # app.player1IdleFrames = []
    #for i in range(7): 
     #   path = f"Cats/White/Idle/frame_{i}.png"
      #  app.player1IdleFrames.append(CMUImage(path)) 

#def loadBlackCatIdleAnimations(app):
 #   app.player2IdleFrames = []
  #  for i in range(7):  # frames 0 through 6
   #     path = f"Cats/Demonics/Idle/frame_{i}.png"
    #    app.player2IdleFrames.append(CMUImage(path))
        
#def catAnimationsOnStep(app):
    #app.catFrameTimer += 1
    #if app.catFrameTimer % 5 == 0:
     #   app.catFrameIndex = (app.catFrameIndex + 1) %len(app.player1IdleFrames)

def userIdentificationValues(app): #initial inputs
    app.player1Username = "Player1"
    app.player2Username = "Player2"
    app.inputText = ''
    app.selectedSprite = 'white'
    app.player1 = None
    app.kittenProfiles = {}

class DiscordKitten: #basically the chaotics players that are the cat avatars. 
    #not related the app discord and any kittens that could be found there
    def __init__(self, name, sprite = None): 
        self.name = name
        self.sprite = sprite
        self.gamesPlayed = 0
        self.wins = 0
        self.losses = 0
    
    def winLossRatio(self):
        if self.losses == 0:
            if self.wins > 0:
                return self.wins
            else:
                return 0
        return rounded (self.wins/self.losses, 2)
    
    def level(self):
        return self.gamesPlayed // 5


###GameStartPage###
def gameStartPage(app):
    gameStartPageStartingValues(app)
    growAndShrinkPlayButton(app)

def gameStartPageDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawRect(app.spX,app.spY,app.spWidth, app.spHeight, fill = 'tan',
            border = app.spBorderColor)
    drawRect(app.playButtonX, app.playButtonY, app.playButtonWidth, 
             app.playButtonHeight, fill = app.playButtonFill, 
             border = app.playButtonBorderColor, align ='center')
    drawLabel("Pounce In!", app.playButtonX, app.playButtonY, size = 30,
              fill = 'black', font = "monospace" )
    drawLabel("GoMeowKu!", app.playButtonX, app.playButtonY - 100,
          size=int(50 * app.titleScale), fill='black', font="monospace")
    drawLabel(app.minecraftSplash, app.playButtonX, app.playButtonY + 200, 
              size = 20, font = "monospace")
    drawRect(app.settingsX, app.settingsY, app.settingsWidth, 
             app.settingsHeight, fill='lightGray', border='black', 
             align='center')
    drawLabel("Pawferences", app.settingsX, app.settingsY, size=12, 
              fill='black',font = "monospace")

def gameStartPageStartingValues(app):
    gameStartDimension(app)
    playButton(app)
    splashTextFromMinecraft(app)
    settingsButtonValues(app)

def settingsButtonValues(app):
    app.settingsX = 440 
    app.settingsY = 470
    app.settingsWidth = 80
    app.settingsHeight = 30

def growAndShrinkPlayButton(app):
    app.playButtonGrowth = math.sin(app.steps/10)*5
    app.playButtonWidth += app.playButtonGrowth
    app.playButtonHeight += app.playButtonGrowth

def splashTextFromMinecraft(app): # chicken jockey, I was inspired
    app.minecraftSplashList =[ "100% More Cats", "Click Meow!", "Purrfection!", 
                          "GoGoGo MEOWKU!", "Flick the Stone!",
                          "15112 is MEOWWWW!!!"]
    value = random.randint(0, 5)
    app.minecraftSplash = app.minecraftSplashList[value]

def playButtonHover(app, mouseX, mouseY):
    if (((app.playButtonX - app.playButtonWidth//2) <mouseX
          <= (app.playButtonX + app.playButtonWidth//2)) and
            ((app.playButtonY - app.playButtonHeight//2) < mouseY <=
             (app.playButtonY + app.playButtonHeight//2))):
        app.playButtonWidth = 230
        app.playButtonHeight = 80
    else:
        app.playButtonWidth = 200
        app.playButtonHeight = 60

def playButton(app): # play button dimensions
    app.playButtonX = 500//2
    app.playButtonY = 500//2
    app.playButtonWidth = 200
    app.playButtonHeight = 60
    app.playButtonFill = "white"
    app.playButtonBorderColor = "black"

def gameStartDimension(app): # all the values for the start page board
    app.spX = 25
    app.spY = 25
    app.spWidth = 450
    app.spHeight = 450
    app.spFill = 'burlyWood'
    app.spBorderColor = 'black'
    
def gameStartPageOnKeyPress(app, key):
    if key == 'space':
        app.starterPage = False
        app.opponentSelectPage = True
    elif key == 's':
        app.settingsPage = True
        app.starterPage = False

def gameStartPageOnMousePress(app, mouseX, mouseY):
    if (((app.playButtonX - app.playButtonWidth//2) <mouseX
          <= (app.playButtonX + app.playButtonWidth//2)) and
            ((app.playButtonY - app.playButtonHeight//2) < mouseY <=
             (app.playButtonY + app.playButtonHeight//2))):
        app.starterPage = False
        app.opponentSelectPage = True
    if ((app.settingsX - app.settingsWidth//2 <= mouseX 
         <= app.settingsX + app.settingsWidth//2) and
        (app.settingsY - app.settingsHeight//2 <= mouseY 
         <= app.settingsY + app.settingsHeight//2)):
        app.starterPage = False
        app.settingsPage = True


#def something that allows me to round the corners of the rectangle
#notes^ this did not work out to draw random circles

################################################################################
########settings page#############
################################################################################
def settingsValues(app):
    app.backButtonX = 60
    app.backButtonY = 470
    app.backButtonWidth = 80
    app.backButtonHeight = 30
    app.tempName = None

def settingsPageDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawLabel('Settings', 250, 50, size = 30, bold = True, font = "monospace")
    drawLabel("Enter Your Name:", 100, 120, size = 18, font = "monospace")
    drawRect(220, 110, 200, 30, fill = 'white', border = 'black')
    drawLabel(app.inputText, 320, 125, size = 16, font = "monospace")
    #drawLabel("Choose Sprite:", 100, 180, size = 18, font = "monospace")
   # drawRect(220, 170, 50, 50, fill = 'lightBlue')
    drawLabel("Press Enter to Confirm", 250, 300, size = 14, font = "monospace")
    drawRect(app.backButtonX, app.backButtonY, app.backButtonWidth, 
             app.backButtonHeight, fill='lightGray', border='black', 
             align='center')
    drawLabel("Back", app.backButtonX, app.backButtonY, size=14, fill='black',
               font = "monospace")

    if hasattr(app, 'player1Kitten'):
        kitten = app.player1Kitten
        drawLabel(f"Username: {kitten.name}", 250, 360, size=14, 
                  font="monospace")
        drawLabel(f"Level: {kitten.level()}", 250, 380, size=14, 
                  font="monospace")
        drawLabel(f"Wins: {kitten.wins} | Losses: {kitten.losses}", 250, 400, 
                  size=14, font="monospace")
        drawLabel(f"W/L Ratio: {kitten.winLossRatio()}", 250, 420, size=14, 
                  font="monospace")

def settingsOnKeyPress(app, key):
    if key == 'backspace':
        app.inputText = app.inputText[:-1]
    elif key == 'enter':
        name = app.inputText.strip()
        if name == '':
            return  
        if name in app.kittenProfiles:
            app.player1Kitten = app.kittenProfiles[name]
        else:
            app.player1Kitten = DiscordKitten(name, "white")
            app.kittenProfiles[name] = app.player1Kitten
        app.player1Username = name
        app.settingsPage = False
        app.starterPage = True


def settingsPageOnMousePress(app, mouseX, mouseY):
    if ((app.backButtonX - app.backButtonWidth//2 <= mouseX <= app.backButtonX 
         + app.backButtonWidth//2) and(app.backButtonY -app.backButtonHeight//2
                                        <= mouseY <= app.backButtonY + 
                                        app.backButtonHeight//2)):
        app.settingsPage = False
        app.starterPage = True
    if  220 <= mouseX <= 420 and 110 <= mouseY <= 140:
        response = app.getTextInput('What is your super cool username?')
        if response == '':
            app.tempName = 'Unknown'
        else:
            app.tempName = response
##############################################
####opponent########
###############################################################################

def opponentPage(app):
    opponentStartingValues(app)

def opponentPageDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawRect(app.opX,app.opY,app.opWidth, app.opHeight, fill = app.opFill,
            border = app.opBorderColor)
    drawRect(app.spX,app.spY,app.spWidth, app.spHeight, fill = 'tan',
            border = app.spBorderColor)
    
    difficulties = ['EASY', 'MEDIUM', 'HARD']
    yPositions = [app.easyButtonY, app.mediumButtonY, app.hardButtonY]

    for i in range(3):
        drawRect(app.opponentButtonX, yPositions[i],
                 app.opponentButtonWidth, app.opponentButtonHeight,
                 fill=app.playButtonFill, border=app.playButtonBorderColor,
                 align='center')
        drawLabel(difficulties[i], app.opponentButtonX, yPositions[i],
                  size=20, fill='black', font='monospace')
    drawLabel("Pick Opponent Difficulty!", app.playButtonX, 
              app.playButtonY - 150, size = 30,
              fill = 'black', font = "monospace")
    
def opponentStartingValues(app):
    opponentPageDimension(app)
    selectButton(app)
    checkerAI(app)

def selectButton(app): # select button dimensions
    app.opponentButtonX = 500//2
    app.easyButtonY = 200
    app.mediumButtonY = 300
    app.hardButtonY = 400
    app.opponentButtonWidth = 100
    app.opponentButtonHeight = 30
    app.playButtonFill = "white"
    app.playButtonBorderColor = "black"

def opponentPageDimension(app): # all the values for the op board
    app.opX = 25
    app.opY = 25
    app.opWidth = 450
    app.opHeight = 450
    app.opFill = 'burlyWood'
    app.opBorderColor = 'black'
    
def opponentPageOnKeyPress(app, key):
    if key == 'space':
        app.gameStage = True
        app.opponentSelectPage = False

def opponentMousePress(app, mouseX, mouseY):
    easyMousePress(app, mouseX, mouseY)
    mediumMousepress(app, mouseX, mouseY)
    hardMousePress(app, mouseX, mouseY)

def hardMousePress(app, mouseX, mouseY):
    if (((app.opponentButtonX - app.opponentButtonWidth//2) <mouseX
          <= (app.opponentButtonX + app.opponentButtonWidth//2)) and
            ((app.hardButtonY - app.opponentButtonHeight//2) < mouseY <=
             (app.hardButtonY + app.opponentButtonHeight//2))):
        app.gameStage = True
        app.opponentSelectPage = False
        app.vsHardAI = True
        app.justEnteredGameStage = True

def mediumMousepress(app, mouseX, mouseY):
    if (((app.opponentButtonX - app.opponentButtonWidth//2) <mouseX
          <= (app.opponentButtonX + app.opponentButtonWidth//2)) and
            ((app.mediumButtonY - app.opponentButtonHeight//2) < mouseY <=
             (app.mediumButtonY + app.opponentButtonHeight//2))):
        app.gameStage = True
        app.opponentSelectPage = False
        app.vsMediumAI = True
        app.justEnteredGameStage = True

def easyMousePress(app, mouseX, mouseY):
    if (((app.opponentButtonX - app.opponentButtonWidth//2) <mouseX
          <= (app.opponentButtonX + app.opponentButtonWidth//2)) and
            ((app.easyButtonY - app.opponentButtonHeight//2) < mouseY <=
             (app.easyButtonY + app.opponentButtonHeight//2))):
        app.gameStage = True
        app.opponentSelectPage = False
        app.vsEasyAI = True
        app.justEnteredGameStage = True

def checkerAI(app):
    app.vsEasyAI = False
    app.vsMediumAI = False
    app.vsHardAI = False

def makeEasyAIMove(app): #def easy - basically place the stone anywhere
    emptyCells = []
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if app.gameBoard[row][col] is None:
                emptyCells.append((row, col))
    if emptyCells:
        row, col = random.choice(emptyCells)
        app.gameBoard[row][col] = app.currentPlayer
        app.playerMoves[app.currentPlayer].add((row, col))

        if checkWin(app, app.gameBoard, row, col, app.currentPlayer):
            app.gameStage = False
            app.timeExpired = True
            app.paused = True
            app.winner = app.currentPlayer
        else:
            toggleTurn(app) 

def makeMediumAIMove(app): #def medium - basically place the stone in the 
    #most optimal spot
    move = strategicMove(app) # my first brain child
    if move is None:
        emptyCells = [
            (row, col) for row in range(app.gameBoardRows)
            for col in range(app.gameBoardCols)
            if app.gameBoard[row][col] is None
        ]
        move = random.choice(emptyCells)

    row, col = move
    app.gameBoard[row][col] = app.currentPlayer
    app.playerMoves[app.currentPlayer].add((row, col))

    if checkWin(app, app.gameBoard, row, col, app.currentPlayer):
        app.timeExpired = True
        app.winner = app.currentPlayer
        app.winnerPage = True
        updateKittenStats(app)
    else:
        toggleTurn(app)

def makeHardAIMove(app):
    if tryWinningMove(app): 
        return
    if blockImmediateWin(app): 
        return
    if blockOpenThree(app): 
        return
    makeBestStrategicMove(app)

def tryWinningMove(app):
    for row, col in getFocusedLegalMoves(app, app.gameBoard):
        app.gameBoard[row][col] = 'player2'
        if checkWin(app, app.gameBoard, row, col, 'player2'):
            app.playerMoves['player2'].add((row, col))
            app.winner = 'player2'
            app.timeExpired = True
            app.winnerPage = True
            updateKittenStats(app)
            return True
        app.gameBoard[row][col] = None
    return False

def blockImmediateWin(app):
    for row, col in getFocusedLegalMoves(app, app.gameBoard):
        app.gameBoard[row][col] = 'player1'
        if checkWin(app, app.gameBoard, row, col, 'player1'):
            app.gameBoard[row][col] = 'player2'
            app.playerMoves['player2'].add((row, col))
            toggleTurn(app)
            return True
        app.gameBoard[row][col] = None
    return False

def blockOpenThree(app):
    for row, col in getFocusedLegalMoves(app, app.gameBoard):
        if createsOpenThree(app, app.gameBoard, row, col, 'player1'):
            app.gameBoard[row][col] = 'player2'
            app.playerMoves['player2'].add((row, col))
            toggleTurn(app)
            return True
    return False

def makeBestStrategicMove(app):
    bestScore = -float('inf')
    bestMove = None
    depth = 2 if app.totalMoves < 10 else 3

    for row, col in getFocusedLegalMoves(app, app.gameBoard):
        app.gameBoard[row][col] = 'player2'
        score = minimax(app, app.gameBoard, depth - 1, False, -float('inf'),
                         float('inf'))
        app.gameBoard[row][col] = None

        if score > bestScore:
            bestScore = score
            bestMove = (row, col)

    if bestMove:
        row, col = bestMove
        app.gameBoard[row][col] = 'player2'
        app.playerMoves['player2'].add((row, col))

        if checkWin(app, app.gameBoard, row, col, 'player2'):
            app.winner = 'player2'
            app.timeExpired = True
            app.winnerPage = True
            updateKittenStats(app)
        else:
            toggleTurn(app)


def createsOpenThree(app, board, row, col, player): # basically the most 
    #important part of strategy in gomoku
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    for drow, dcol in directions:
        count = 1
        openEnds = 0
        for d in [-1, 1]:
            i = 1
            while True:
                newRow = row + i * drow * d
                newCol = col + i * dcol * d
                if (0 <= newRow < app.gameBoardRows and 
                    0 <= newCol < app.gameBoardCols):
                    if board[newRow][newCol] == player:
                        count += 1
                        i += 1
                    elif board[newRow][newCol] is None:
                        openEnds += 1
                        break
                    else:
                        break
                else:
                    break
        if count == 3 and openEnds == 2:
            return True
    return False

def minimax(app, board, depth, isMaximizing, alpha, beta):
    #https://www.datacamp.com/tutorial/minimax-algorithm-for-ai-in-python
    winner = checkFullWin(app, board)
    if winner == 'player2': return 10000
    elif winner == 'player1': return -10000
    if depth == 0: return evaluateBoard(app, board)

    if isMaximizing:
        maxEval = -float('inf')
        for move in getFocusedLegalMoves(app, board):
            row, col = move
            board[row][col] = 'player2'
            eval = minimax(app, board, depth-1, False, alpha, beta)
            board[row][col] = None
            maxEval = max(maxEval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha: break
        return maxEval
    else:
        minEval = float('inf')
        for move in getFocusedLegalMoves(app, board):
            row, col = move
            board[row][col] = 'player1'
            eval = minimax(app, board, depth-1, True, alpha, beta)
            board[row][col] = None
            minEval = min(minEval, eval)
            beta = min(beta, eval)
            if beta <= alpha: break
        return minEval
    
def evaluateBoard(app, board):
    score = 0
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if board[row][col] == 'player2':
                score += scoreCell(app, row, col, 'player2')
            elif board[row][col] == 'player1':
                score -= scoreCell(app, row, col, 'player1') * 1.2 
                 # prioritize defense
    return score

def checkFullWin(app, board):
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if board[row][col] is not None:
                if checkWin(app, board, row, col, board[row][col]):
                    return board[row][col]
    return None


#https://tictactoefree.com/tips/how-to-win-gomoku
#basically what I used for the medium AI
def strategicMove(app): # this ai is less powerful than the previous because 
    #it uses a scoring system
    curr = 'player2'
    opp = 'player1'
    moves = []
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if app.gameBoard[row][col] is None:
                scoreSelf = scoreCell(app, row, col, curr)
                scoreBlock = scoreCell(app, row, col, opp)
                totalScore = max(scoreSelf, scoreBlock)
                if totalScore > 0:
                    moves.append((totalScore, (row, col)))
    if moves:
        moves.sort(reverse=True)
        return moves[0][1]
    return None

def isOpen(app, row, col):
    return (0 <= row < app.gameBoardRows and
            0 <= col < app.gameBoardCols and
            app.gameBoard[row][col] is None)

def scoreCell(app, row, col, player):
    if not isOpen(app, row, col):
        return 0
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    score = 0
    for dr, dc in directions:
        count, openEnds = 1, 0
        for d in [1, -1]:
            for i in range(1, 5):
                newRow, newCol = row + d * i * dr, col + d * i * dc
                if (0 <= newRow < app.gameBoardRows and 
                    0 <= newCol < app.gameBoardCols):
                    if app.gameBoard[newRow][newCol] == player:
                        count += 1
                    elif app.gameBoard[newRow][newCol] is None:
                        openEnds += 1
                        break
                    else:
                        break
        score = scoreSheetCuzOverLine(app, count, score, openEnds)
    score += 50 * centerPriority(row, col, size=app.gameBoardRows)
    return score

def scoreSheetCuzOverLine(app, count, score, openEnds):
    if count >= 5:
        score += 10000
    elif count == 4 and openEnds == 2:
        score += 2000
    elif count == 4:
        score += 1000
    elif count == 3 and openEnds == 2:
        score += 1500
    elif count == 3:
        score += 500
    elif count == 2 and openEnds == 2:
        score += 300
    return score
    
def getLegalMoves(app, board):
    return [(row, col) for row in range(app.gameBoardRows) 
            for col in range(app.gameBoardCols) if board[row][col] is None]



def getFocusedLegalMoves(app, board, radius=2):
    moves = set()
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if board[row][col] is not None:
                for drow in range(-radius, radius+1):
                    for dcol in range(-radius, radius+1):
                        newRow, newCol = row+drow, col+dcol
                        if (0 <= newRow < app.gameBoardRows and 
                            0 <= newCol < app.gameBoardCols):
                            if board[newRow][newCol] is None:
                                moves.add((newRow, newCol))
    if not moves:
        for newRow in range(app.gameBoardRows):
            for newCol in range(app.gameBoardCols):
                if board[newRow][newCol] is None:
                    moves.add((newRow, newCol))
    return list(moves)   

def centerPriority(row, col, size=19):
    center = size // 2
    return max(0, size - (abs(center - row) + abs(center - col)))

def checkWin(app, board, row, col, player):
    directions = [(1,0), (0,1), (1,1), (1,-1)]
    for dr, dc in directions:
        count = 1
        for i in [-1, 1]:
            newRow, newCol = row, col
            while True:
                newRow += dr*i
                newCol += dc*i
                if ((0 <= newRow < app.gameBoardRows) and
                    (0 <= newCol < app.gameBoardCols) and
                    (board[newRow][newCol] == player)):
                    count += 1
                else:
                    break
        if count >= 5:
            return True
    return False

################################################################################
####Game STAGE#####  
###############################################################################

def gameStagePage(app):
    #timer stuff##
    app.timePerTurn = 45
    app.turnTimeRemaining = 45
    app.totalTimePerPlayer = 1200
    app.totalTimeRemaining = {'player1':1200, "player2": 1200}
    app.timeExpired = False
    app.winner = None
    gameBoard(app)
    playerValues(app)
    #mouse stuff
    app.gameMouseX = 0
    app.gameMouseY = 0 
    app.currentPlayer = 'player1'
    #moves
    app.playerMoves= {
        'player1': set(),
        'player2': set() }

def gameStageOnStep(app): #timer
    app.turnTimeRemaining -= 1
    app.totalTimeRemaining[app.currentPlayer] -= 1
    app.totalGameTime += 1/app.stepsPerSecond

    for key in list(app.animatingMoves):
        app.animatingMoves[key] += 0.1
        if app.animatingMoves[key] >= 1:
            del app.animatingMoves[key]

    gameStageOnStepPlayer2(app)

    if app.turnTimeRemaining <= 0:
        toggleTurn(app)
        app.turnTimeRemaining = app.timePerTurn
    if app.totalTimeRemaining[app.currentPlayer] <= 0:
        app.timeExpired = True
        app.gameStage = False
        if app.currentPlayer == "player1":
            app.winner = 'player2'
        else:
            app.winner = 'player1'

def gameStageOnStepPlayer2(app):
    if app.currentPlayer == 'player2':
        app.aiTimer +=1 /app.stepsPerSecond
        if app.vsEasyAI and app.aiTimer >= 12:
            makeEasyAIMove(app)
            app.aiTimer = 0
            return
        if app.vsMediumAI and app.aiTimer >= 8:
            makeMediumAIMove(app)
            app.aiTimer = 0
            return
        if app.vsHardAI and app.aiTimer >= 5:
            makeHardAIMove(app)
            app.aiTimer = 0
            return

#gameboard#
def gameBoard(app):
    app.gameBoardWidth = 400
    app.gameBoardHeight = 400
    app.gameBoardRows = 19
    app.gameBoardCols = 19
    app.gameBoardTop = 0 + 75
    app.gameBoardLeft = 0+ 50
    app.cellBorderWidth = 2
    app.gameBoard = [([None]*app.gameBoardCols) for row in range
                     (app.gameBoardRows)]
    app.boardLabelCenter = 50

def drawGameTimer(app):
    if app.timeExpired:
        if app.winner:
            drawLabel(f"{app.currentPlayer} loses", 250, 250-20, size=30,
                  fill = 'red', bold = True)
            drawLabel(f"{app.winner} wins!", 250, 250+20, size = 30,
                  fill ='white', bold = True )
    

def drawPlayerTimers(app):
    #player 1
    drawLabel(f"{app.player1Username}", 80, 40, size = 16, fill = "black", 
              bold = True, font = "monospace")
    if app.currentPlayer == 'player1':
        drawLabel(f"{int(app.turnTimeRemaining)}s", 150, 50, size =14,
              fill = 'black', font = "monospace")
    drawRect(10, 55, 100, 10, fill = 'red')
    drawRect(10, 55, app.totalTimeRemaining['player1']/1200*100, 10,
             fill = 'green')
    drawCircle(60,15,10,fill = 'white', border = 'black')

    ###player 2
    drawLabel(f"{app.player2Username}", 400, 40, size = 16, fill = "black", 
              bold = True, font ="monospace", align = 'left')
    if app.currentPlayer == 'player2':
        drawLabel(f"{int(app.turnTimeRemaining)}s", 350, 50, size =14,
              fill = 'black', font = "monospace")
    drawRect(400, 55, 100, 10, fill = 'red')
    drawRect(400, 55, app.totalTimeRemaining['player2']/1200*100, 10,
             fill = 'green')
    drawCircle(440, 15, 10, fill = 'black', border = 'white')
    if app.currentPlayer == 'player1':
        drawLabel("Current Turn!", 150, 65, size = 10, fill = 'black',
                  font = "monospace")
    else:
        drawLabel("Current Turn!", 350, 65, size = 10, fill = 'black', 
                  font = "monospace")
    

###from cmu cs academy####
def gameBoardDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawRect(app.gameBoardLeft, app.gameBoardTop, app.gameBoardWidth,
             app.gameBoardHeight, fill='beige', border='black')
    drawGameBoardBorder(app)
    drawBoard(app)
    drawGameTimer(app)
    drawPlayerTimers(app)
    drawLabel('Gomeowku', 250, app.boardLabelCenter-30, size = 45, fill='black', 
              font = "monospace", opacity=min(100, app.steps * 2))
    if app.steps % 100 < 50:
        drawLabel(f"{app.currentPlayer}'s Turn", app.width//2, 480, 
                  size=14, fill='black', font='monospace', bold=True)
    
def drawBoard(app):
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            drawCell(app, row, col, app.gameBoard[row][col])

def drawCell(app, row, col, color):
    cellLeft, cellTop = getCellLeftTop(app, row, col)
    cellWidth, cellHeight = getCellSize(app)
    if (row + col) % 2 == 0:
        fillColor = rgb(222, 184, 135)  # burlyWood base
    else:
        fillColor = rgb(210, 180, 140)  # light tan
    drawRect(cellLeft, cellTop, cellWidth, cellHeight,
                  fill=fillColor, border='sienna', borderWidth=1)
    
    drawLine(cellLeft, cellTop, cellLeft + cellWidth, cellTop, 
             fill='sienna', opacity=30)
    drawLine(cellLeft, cellTop, cellLeft, cellTop + cellHeight,
              fill='sienna', opacity=30)

    if (row, col) in app.animatingMoves:
        progress = app.animatingMoves[(row, col)]
        radius = progress * min(cellWidth, cellHeight) * 0.4
        cx = cellLeft + cellWidth / 2
        cy = cellTop + cellHeight / 2
        if color == 'player1':
            drawCircle(cx, cy, radius, fill='white', border='gray')
        elif color == 'player2':
            drawCircle(cx, cy, radius, fill='black', border='gray')
    elif color:
        cx = cellLeft + cellWidth / 2
        cy = cellTop + cellHeight / 2
        radius = min(cellWidth, cellHeight) * 0.4
        if color == 'player1':
            drawCircle(cx, cy, radius, fill='white', border='gray')
        elif color == 'player2':
            drawCircle(cx, cy, radius, fill='black', border='gray')

def getCellLeftTop(app, row, col):
    cellWidth, cellHeight = getCellSize(app)
    cellLeft = app.gameBoardLeft + col * cellWidth
    cellTop = app.gameBoardTop + row * cellHeight
    return (cellLeft, cellTop)

def getCellSize(app):
    cellWidth = app.gameBoardWidth / app.gameBoardCols
    cellHeight = app.gameBoardHeight / app.gameBoardRows
    return (cellWidth, cellHeight)

def drawGameBoardBorder(app):
    drawRect(app.gameBoardLeft, app.gameBoardTop, app.gameBoardWidth,
            app.gameBoardHeight, fill='burlyWood', border='black',
           borderWidth=2*app.cellBorderWidth)
 #### end from cmu cs academy###########
 
def gameAnimations(app):
    hoverStone(app, app.gameMouseX, app.gameMouseY)


def hoverStone(app, mouseX, mouseY):
    cellWidth, cellHeight = getCellSize(app)
    col = int((mouseX - app.gameBoardLeft) / cellWidth)
    row = int((mouseY - app.gameBoardTop) / cellHeight)

    if (0 <= row < app.gameBoardRows and 0 <= col < app.gameBoardCols 
        and app.currentPlayer == 'player1'):
        if app.gameBoard[row][col] is None:
            cx = app.gameBoardLeft + col * cellWidth + cellWidth / 2
            cy = app.gameBoardTop + row * cellHeight + cellHeight / 2

            drawRect(app.gameBoardLeft + col * cellWidth,
                     app.gameBoardTop + row * cellHeight, 
                     cellWidth, cellHeight, fill = None,
                     border='magenta', borderWidth=1, dashes=False)
        
            drawCircle(cx, cy, cellWidth / 3,
                       fill=app.previousColor, border='gray',
                       dashes=True, opacity=70)
    
def stoneValues(app):
    if app.currentPlayer == 'player1':
        app.playerColor = 'white'
        app.previousColor = 'white'
    if app.currentPlayer == 'player2':
        app.playerColor = 'black'
        app.player2Color = 'black'
        app.previousColor = 'black'

def playerValues(app):
    checkerAI(app)
    toggleTurn(app)

def toggleTurn(app):
    if app.currentPlayer == 'player1':
        app.currentPlayer = 'player2'
    else:
        app.currentPlayer = 'player1'
    app.turnTimeRemaining = app.timePerTurn
    app.totalMoves+=1
    app.aiTimer = 0
    stoneValues(app)

##Mouse##
def gameMousePress(app, mouseX, mouseY):
    if app.justEnteredGameStage:
        app.justEnteredGameStage = False
        return
    if app.currentPlayer == 'player1':
        cellWidth, cellHeight = getCellSize(app)
        col = int((mouseX - app.gameBoardLeft) /cellWidth)
        row = int((mouseY - app.gameBoardTop)/ cellHeight)

        if ((0 <= row < app.gameBoardRows) and (0<= col < app.gameBoardCols)
            and (app.gameBoard[row][col] ==None and not app.timeExpired)):
            app.gameBoard[row][col] = app.currentPlayer
            app.playerMoves[app.currentPlayer].add((row,col))
            
            if checkWin(app, app.gameBoard, row, col, app.currentPlayer):
                app.gameStage = False
                app.timeExpired = True
                app.paused = True
                app.gameStage = False
                app.winner = app.currentPlayer
                app.winnerPage = True
                updateKittenStats(app)
            else:
                toggleTurn(app)
                app.turnTimeRemaining = app.timePerTurn


def updateKittenStats(app):
    if app.winner == 'player1' and hasattr(app, 'player1Kitten'):
        app.player1Kitten.gamesPlayed += 1
        app.player1Kitten.wins += 1
    elif app.winner == 'player2' and hasattr(app, 'player1Kitten'):
        app.player1Kitten.gamesPlayed += 1
        app.player1Kitten.losses += 1

################################################################################
###########Final Page####################
################################################################################
def finalPageValues(app):
    app.totalGameTime = 0

def drawWinnerPage(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawLabel(f"{app.winner} Wins!", app.width//2, 60, size=30, bold=True,
              font = "monospace")
   # if app.winner == 'player1' and app.player1IdleFrames:
    #    drawImage(app.player1IdleFrames[app.catFrameIndex], app.width//2-50,
    #  60)
    #elif app.winner == 'player2' and app.player2IdleFrames:
    #    drawImage(app.player2IdleFrames[app.catFrameIndex], app.width//2-50, 
    # 60)
    drawLabel(f"Total Moves: {app.totalMoves}", app.width//2, 120, size=18,
              font = "monospace")
    drawLabel(f"Total Time: {int(app.totalGameTime)} seconds", app.width//2, 
              150, size=18, font = "monospace")

    if hasattr(app, 'player1Kitten'):
        kitten = app.player1Kitten
        drawLabel(f"{kitten.name} (Player 1) Stats:", app.width//2, 
                  180, size=18, font = "monospace")
        drawLabel(f"Level: {kitten.level()}", app.width//2, 200, 
                  size=14, font = "monospace")
        drawLabel(f"W/L Ratio: {kitten.winLossRatio()}", app.width//2, 220,
                   size=14, font = "monospace")

    if (hasattr(app, 'kittenProfiles') and 
        app.player2Username in app.kittenProfiles):
        opponent = app.kittenProfiles[app.player2Username]
        drawLabel(f"{opponent.name} (Player 2) Stats:", app.width//2, 250, 
                  size=18, font = "monospace")
        drawLabel(f"Level: {opponent.level()}", app.width//2, 270, size=14, 
                  font = "monospace")
        drawLabel(f"W/L Ratio: {opponent.winLossRatio()}", app.width//2, 290, 
                  size=14, font = "monospace")

    drawRect(150, 300, 200, 40, fill='lightgreen', border='black')
    drawLabel("Rematch", 250, 320, size=16, bold=True, font = "monospace")
    drawRect(150, 360, 200, 40, fill='lightblue', border='black')
    drawLabel("Return to Litter Box", 250, 380, size=16, bold=True, 
              font = "monospace")

def winnerPageMousePress(app, mouseX, mouseY):
    if 150 <= mouseX <= 350:
        if 300 <= mouseY <= 340:
            resetGame(app)
        elif 360 <= mouseY <= 400:
            app.starterPage = True
            app.winnerPage = False
            app.totalMoves = 0
            app.totalGameTime = 0
            app.vsEasyAI = False
            app.vsMediumAI = False
            app.vsHardAI = False

###############################################################################
###     MAIN      #####################################
###############################################
def resetGame(app):
    app.animatingMoves = {}
    app.totalMoves = 0
    app.totalGameTime = 0
    app.turnTimeRemaining = app.timePerTurn
    app.totalTimeRemaining = {'player1': 1200, 'player2': 1200}
    app.currentPlayer = 'player1'
    app.aiTimer = 0
    app.timeExpired = False
    app.winner = None
    gameBoard(app)  # Reset the board
    app.playerMoves = {'player1': set(), 'player2': set()}
    app.winnerPage = False
    app.gameStage = True

def onAppStart(app): 
    #loadBlackCatIdleAnimations(app)
    #loadWhiteCatIdleAnimations(app)
    app.titleScale = 1.0
    app.justEnteredGameStage = False
    app.catFrameIndex = 0
    app.catFrameTimer =0
    app.aiTimer =0
    app.currentPlayer = 'player1'
    app.steps = 0 
    app.totalGameTime = 0
    app.stepsPerSecond = 1
    app.starterPage = True
    app.opponentSelectPage = False
    app.gameStage = False
    app.paused = False
    app.settingsPage = False
    app.winnerPage = False
    app.totalMoves = 0
    app.player1Color = 'white'
    app.player2Color = 'black'
    app.animatingMoves = {}

############################################################################
    stoneValues(app)
    gameStagePage(app)
    gameStartPage(app)
    opponentPage(app)
    userIdentificationValues(app)
    settingsValues(app)
    app.player1Kitten = DiscordKitten("Player1", "white")
    app.kittenProfiles["Player1"] = app.player1Kitten
    app.player2Kitten = DiscordKitten("Player2", "black")
    app.kittenProfiles["Player2"] = app.player2Kitten

def onMousePress(app, mouseX, mouseY):
    if app.starterPage:
        gameStartPageOnMousePress(app, mouseX, mouseY)
    if app.opponentSelectPage:
        opponentMousePress(app, mouseX, mouseY)
    if app.gameStage:
        gameMousePress(app, mouseX, mouseY)
    if app.paused:
        pass
    if app.settingsPage:
        settingsPageOnMousePress(app, mouseX, mouseY)
    if app.winnerPage:
        winnerPageMousePress(app, mouseX, mouseY)

def onKeyPress(app,key):
    if app.starterPage:
        gameStartPageOnKeyPress(app,key)
    if app.opponentSelectPage:
        opponentPageOnKeyPress(app, key)

    if app.settingsPage:
        settingsOnKeyPress(app, key)

def redrawAll(app):
    if app.starterPage:
        gameStartPageDraw(app)
    if app.opponentSelectPage:
        opponentPageDraw(app)
    if app.gameStage:
        gameBoardDraw(app)
        gameAnimations(app)

    if app.settingsPage:
        settingsPageDraw(app)
    if app.winnerPage:
        drawWinnerPage(app)

def onStep(app):
    app.steps += 1
    if app.gameStage:
        gameStageOnStep(app)
   # catAnimationsOnStep(app)
    app.titleScale = 1.0 + 0.05* math.sin(app.steps*20)

def onMouseMove(app, mouseX, mouseY):
    if app.starterPage:
        playButtonHover(app, mouseX, mouseY)
    if app.gameStage:
        app.gameMouseX = mouseX
        app.gameMouseY = mouseY

def main():
    runApp(width=500, height= 500)
main()