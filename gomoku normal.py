from cmu_graphics import *
import math
import random

###################### cats / users ######################

def userIdentificationValues(app):
    app.player1Username = "Player1"
    app.player2Username = "Player2"
    app.inputText = ''
    app.selectedSprite = 'white'
    app.player1 = None
    app.kittenProfiles = {}

class DiscordKitten:
    def __init__(self, name, sprite=None): 
        self.name = name
        self.sprite = sprite
        self.gamesPlayed = 0
        self.wins = 0
        self.losses = 0
    
    def winLossRatio(self):
        if self.losses == 0:
            if self.wins > 0:
                return self.wins
            return 0
        return round(self.wins / self.losses, 2)
    
    def level(self):
        return self.gamesPlayed // 5


###################### start page ######################

def gameStartPage(app):
    gameStartPageStartingValues(app)
    growAndShrinkPlayButton(app)

def gameStartPageDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawRect(app.spX, app.spY, app.spWidth, app.spHeight,
             fill='tan', border=app.spBorderColor)

    drawRect(app.playButtonX, app.playButtonY,
             app.playButtonWidth, app.playButtonHeight,
             fill=app.playButtonFill,
             border=app.playButtonBorderColor,
             align='center')

    drawLabel("Pounce In!", app.playButtonX, app.playButtonY,
              size=30, fill='black', font="monospace")

    drawLabel("GoMeowKu!", app.playButtonX, app.playButtonY - 100,
              size=int(50 * app.titleScale),
              fill='black', font="monospace")

    drawLabel(app.minecraftSplash, app.playButtonX, app.playButtonY + 200,
              size=20, font="monospace")

    drawRect(app.settingsX, app.settingsY,
             app.settingsWidth, app.settingsHeight,
             fill='lightGray', border='black',
             align='center')

    drawLabel("Pawferences", app.settingsX, app.settingsY,
              size=12, fill='black', font="monospace")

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
    app.playButtonGrowth = math.sin(app.steps / 10) * 5
    app.playButtonWidth += app.playButtonGrowth
    app.playButtonHeight += app.playButtonGrowth

def splashTextFromMinecraft(app):
    app.minecraftSplashList = [
        "100% More Cats",
        "Click Meow!",
        "Purrfection!",
        "GoGoGo MEOWKU!",
        "Flick the Stone!",
        "15112 is MEOWWWW!!!"
    ]
    value = random.randint(0, len(app.minecraftSplashList) - 1)
    app.minecraftSplash = app.minecraftSplashList[value]

def playButtonHover(app, mouseX, mouseY):
    if ((app.playButtonX - app.playButtonWidth // 2) < mouseX <=
        (app.playButtonX + app.playButtonWidth // 2) and
        (app.playButtonY - app.playButtonHeight // 2) < mouseY <=
        (app.playButtonY + app.playButtonHeight // 2)):
        app.playButtonWidth = 230
        app.playButtonHeight = 80
    else:
        app.playButtonWidth = 200
        app.playButtonHeight = 60

def playButton(app):
    app.playButtonX = 250
    app.playButtonY = 250
    app.playButtonWidth = 200
    app.playButtonHeight = 60
    app.playButtonFill = "white"
    app.playButtonBorderColor = "black"

def gameStartDimension(app):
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
    if ((app.playButtonX - app.playButtonWidth // 2) < mouseX <=
        (app.playButtonX + app.playButtonWidth // 2) and
        (app.playButtonY - app.playButtonHeight // 2) < mouseY <=
        (app.playButtonY + app.playButtonHeight // 2)):
        app.starterPage = False
        app.opponentSelectPage = True

    if ((app.settingsX - app.settingsWidth // 2 <= mouseX <=
         app.settingsX + app.settingsWidth // 2) and
        (app.settingsY - app.settingsHeight // 2 <= mouseY <=
         app.settingsY + app.settingsHeight // 2)):
        app.starterPage = False
        app.settingsPage = True


###################### settings page ######################

def settingsValues(app):
    app.backButtonX = 60
    app.backButtonY = 470
    app.backButtonWidth = 80
    app.backButtonHeight = 30
    app.tempName = None

def settingsPageDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')

    drawLabel('Settings', 250, 50,
              size=30, bold=True, font="monospace")

    drawLabel("Enter Your Name:", 100, 120,
              size=18, font="monospace")

    drawRect(220, 110, 200, 30,
             fill='white', border='black')

    drawLabel(app.inputText, 320, 125,
              size=16, font="monospace")

    drawLabel("Type name, then press Enter to confirm",
              250, 300, size=14, font="monospace")

    drawRect(app.backButtonX, app.backButtonY,
             app.backButtonWidth, app.backButtonHeight,
             fill='lightGray', border='black',
             align='center')

    drawLabel("Back", app.backButtonX, app.backButtonY,
              size=14, fill='black', font="monospace")

    if hasattr(app, 'player1Kitten'):
        kitten = app.player1Kitten
        drawLabel(f"Username: {kitten.name}", 250, 360,
                  size=14, font="monospace")
        drawLabel(f"Level: {kitten.level()}", 250, 380,
                  size=14, font="monospace")
        drawLabel(f"Wins: {kitten.wins} | Losses: {kitten.losses}",
                  250, 400, size=14, font="monospace")
        drawLabel(f"W/L Ratio: {kitten.winLossRatio()}",
                  250, 420, size=14, font="monospace")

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
        app.inputText = ''
        app.settingsPage = False
        app.starterPage = True

    elif key == 'space':
        app.inputText += ' '

    elif len(key) == 1:
        app.inputText += key

def settingsPageOnMousePress(app, mouseX, mouseY):
    if ((app.backButtonX - app.backButtonWidth // 2 <= mouseX <=
         app.backButtonX + app.backButtonWidth // 2) and
        (app.backButtonY - app.backButtonHeight // 2 <= mouseY <=
         app.backButtonY + app.backButtonHeight // 2)):
        app.settingsPage = False
        app.starterPage = True


###################### opponent page ######################

def opponentPage(app):
    opponentStartingValues(app)

def opponentPageDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')
    drawRect(app.opX, app.opY, app.opWidth, app.opHeight,
             fill=app.opFill, border=app.opBorderColor)

    difficulties = ['EASY', 'MEDIUM', 'HARD']
    yPositions = [app.easyButtonY, app.mediumButtonY, app.hardButtonY]

    for i in range(3):
        drawRect(app.opponentButtonX, yPositions[i],
                 app.opponentButtonWidth, app.opponentButtonHeight,
                 fill=app.playButtonFill,
                 border=app.playButtonBorderColor,
                 align='center')
        drawLabel(difficulties[i],
                  app.opponentButtonX, yPositions[i],
                  size=20, fill='black', font='monospace')

    drawLabel("Pick Opponent Difficulty!",
              app.playButtonX, app.playButtonY - 150,
              size=30, fill='black', font="monospace")
    
def opponentStartingValues(app):
    opponentPageDimension(app)
    selectButton(app)

def selectButton(app):
    app.opponentButtonX = 250
    app.easyButtonY = 200
    app.mediumButtonY = 300
    app.hardButtonY = 400
    app.opponentButtonWidth = 100
    app.opponentButtonHeight = 30
    app.playButtonFill = "white"
    app.playButtonBorderColor = "black"

def opponentPageDimension(app):
    app.opX = 25
    app.opY = 25
    app.opWidth = 450
    app.opHeight = 450
    app.opFill = 'burlyWood'
    app.opBorderColor = 'black'
    
def opponentPageOnKeyPress(app, key):
    pass

def opponentMousePress(app, mouseX, mouseY):
    easyMousePress(app, mouseX, mouseY)
    mediumMousepress(app, mouseX, mouseY)
    hardMousePress(app, mouseX, mouseY)

def hardMousePress(app, mouseX, mouseY):
    if ((app.opponentButtonX - app.opponentButtonWidth // 2 < mouseX <=
         app.opponentButtonX + app.opponentButtonWidth // 2) and
        (app.hardButtonY - app.opponentButtonHeight // 2 < mouseY <=
         app.hardButtonY + app.opponentButtonHeight // 2)):
        startGameWithAI(app, "hard")

def mediumMousepress(app, mouseX, mouseY):
    if ((app.opponentButtonX - app.opponentButtonWidth // 2 < mouseX <=
         app.opponentButtonX + app.opponentButtonWidth // 2) and
        (app.mediumButtonY - app.opponentButtonHeight // 2 < mouseY <=
         app.mediumButtonY + app.opponentButtonHeight // 2)):
        startGameWithAI(app, "medium")

def easyMousePress(app, mouseX, mouseY):
    if ((app.opponentButtonX - app.opponentButtonWidth // 2 < mouseX <=
         app.opponentButtonX + app.opponentButtonWidth // 2) and
        (app.easyButtonY - app.opponentButtonHeight // 2 < mouseY <=
         app.easyButtonY + app.opponentButtonHeight // 2)):
        startGameWithAI(app, "easy")

def startGameWithAI(app, difficulty):
    app.starterPage = False
    app.opponentSelectPage = False
    app.settingsPage = False
    app.winnerPage = False
    app.gameStage = True

    app.vsEasyAI = difficulty == "easy"
    app.vsMediumAI = difficulty == "medium"
    app.vsHardAI = difficulty == "hard"

    resetGame(app)
    app.gameStage = True


###################### AI ######################

def makeEasyAIMove(app):
    emptyCells = []

    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if app.gameBoard[row][col] is None:
                emptyCells.append((row, col))

    if emptyCells:
        row, col = random.choice(emptyCells)
        app.gameBoard[row][col] = app.currentPlayer
        app.playerMoves[app.currentPlayer].add((row, col))
        app.animatingMoves[(row, col)] = 0

        if checkWin(app, app.gameBoard, row, col, app.currentPlayer):
            app.gameStage = False
            app.timeExpired = True
            app.winner = app.currentPlayer
            app.winnerPage = True
            updateKittenStats(app)
        else:
            toggleTurn(app)

def makeMediumAIMove(app):
    move = strategicMove(app)

    if move is None:
        emptyCells = [
            (row, col)
            for row in range(app.gameBoardRows)
            for col in range(app.gameBoardCols)
            if app.gameBoard[row][col] is None
        ]

        if len(emptyCells) == 0:
            return

        move = random.choice(emptyCells)

    row, col = move
    app.gameBoard[row][col] = app.currentPlayer
    app.playerMoves[app.currentPlayer].add((row, col))
    app.animatingMoves[(row, col)] = 0

    if checkWin(app, app.gameBoard, row, col, app.currentPlayer):
        app.gameStage = False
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
            app.animatingMoves[(row, col)] = 0
            app.winner = 'player2'
            app.gameStage = False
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
            app.animatingMoves[(row, col)] = 0
            toggleTurn(app)
            return True

        app.gameBoard[row][col] = None

    return False

def blockOpenThree(app):
    for row, col in getFocusedLegalMoves(app, app.gameBoard):
        if createsOpenThree(app, app.gameBoard, row, col, 'player1'):
            app.gameBoard[row][col] = 'player2'
            app.playerMoves['player2'].add((row, col))
            app.animatingMoves[(row, col)] = 0
            toggleTurn(app)
            return True

    return False

def makeBestStrategicMove(app):
    bestScore = -float('inf')
    bestMove = None
    depth = 2 if app.totalMoves < 10 else 3

    for row, col in getFocusedLegalMoves(app, app.gameBoard):
        app.gameBoard[row][col] = 'player2'

        score = minimax(app, app.gameBoard,
                        depth - 1, False,
                        -float('inf'), float('inf'))

        app.gameBoard[row][col] = None

        if score > bestScore:
            bestScore = score
            bestMove = (row, col)

    if bestMove:
        row, col = bestMove
        app.gameBoard[row][col] = 'player2'
        app.playerMoves['player2'].add((row, col))
        app.animatingMoves[(row, col)] = 0

        if checkWin(app, app.gameBoard, row, col, 'player2'):
            app.winner = 'player2'
            app.gameStage = False
            app.timeExpired = True
            app.winnerPage = True
            updateKittenStats(app)
        else:
            toggleTurn(app)

def createsOpenThree(app, board, row, col, player):
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]

    for drow, dcol in directions:
        count = 1
        openEnds = 0

        for d in [-1, 1]:
            i = 1

            while True:
                newRow = row + i * drow * d
                newCol = col + i * dcol * d

                if 0 <= newRow < app.gameBoardRows and 0 <= newCol < app.gameBoardCols:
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
    winner = checkFullWin(app, board)

    if winner == 'player2':
        return 10000
    elif winner == 'player1':
        return -10000

    if depth == 0:
        return evaluateBoard(app, board)

    if isMaximizing:
        maxEval = -float('inf')

        for row, col in getFocusedLegalMoves(app, board):
            board[row][col] = 'player2'
            result = minimax(app, board, depth - 1, False, alpha, beta)
            board[row][col] = None

            maxEval = max(maxEval, result)
            alpha = max(alpha, result)

            if beta <= alpha:
                break

        return maxEval

    else:
        minEval = float('inf')

        for row, col in getFocusedLegalMoves(app, board):
            board[row][col] = 'player1'
            result = minimax(app, board, depth - 1, True, alpha, beta)
            board[row][col] = None

            minEval = min(minEval, result)
            beta = min(beta, result)

            if beta <= alpha:
                break

        return minEval

def evaluateBoard(app, board):
    score = 0

    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if board[row][col] == 'player2':
                score += scoreCell(app, row, col, 'player2')
            elif board[row][col] == 'player1':
                score -= scoreCell(app, row, col, 'player1') * 1.2

    return score

def checkFullWin(app, board):
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if board[row][col] is not None:
                if checkWin(app, board, row, col, board[row][col]):
                    return board[row][col]

    return None

def strategicMove(app):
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
    return (
        0 <= row < app.gameBoardRows and
        0 <= col < app.gameBoardCols and
        app.gameBoard[row][col] is None
    )

def scoreCell(app, row, col, player):
    if not isOpen(app, row, col):
        return 0

    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    score = 0

    for dr, dc in directions:
        count = 1
        openEnds = 0

        for d in [1, -1]:
            for i in range(1, 5):
                newRow = row + d * i * dr
                newCol = col + d * i * dc

                if 0 <= newRow < app.gameBoardRows and 0 <= newCol < app.gameBoardCols:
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
    return [
        (row, col)
        for row in range(app.gameBoardRows)
        for col in range(app.gameBoardCols)
        if board[row][col] is None
    ]

def getFocusedLegalMoves(app, board, radius=2):
    moves = set()

    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            if board[row][col] is not None:
                for drow in range(-radius, radius + 1):
                    for dcol in range(-radius, radius + 1):
                        newRow = row + drow
                        newCol = col + dcol

                        if 0 <= newRow < app.gameBoardRows and 0 <= newCol < app.gameBoardCols:
                            if board[newRow][newCol] is None:
                                moves.add((newRow, newCol))

    if not moves:
        center = app.gameBoardRows // 2
        moves.add((center, center))

    return list(moves)

def centerPriority(row, col, size=19):
    center = size // 2
    return max(0, size - (abs(center - row) + abs(center - col)))

def checkWin(app, board, row, col, player):
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]

    for dr, dc in directions:
        count = 1

        for i in [-1, 1]:
            newRow = row
            newCol = col

            while True:
                newRow += dr * i
                newCol += dc * i

                if (
                    0 <= newRow < app.gameBoardRows and
                    0 <= newCol < app.gameBoardCols and
                    board[newRow][newCol] == player
                ):
                    count += 1
                else:
                    break

        if count >= 5:
            return True

    return False


###################### game stage ######################

def gameStagePage(app):
    app.timePerTurn = 45
    app.turnTimeRemaining = 45
    app.totalTimePerPlayer = 1200
    app.totalTimeRemaining = {
        'player1': 1200,
        'player2': 1200
    }

    app.timeExpired = False
    app.winner = None

    gameBoard(app)

    app.gameMouseX = 0
    app.gameMouseY = 0 
    app.currentPlayer = 'player1'

    app.playerMoves = {
        'player1': set(),
        'player2': set()
    }

    stoneValues(app)

def gameStageOnStep(app):
    app.turnTimeRemaining -= 1
    app.totalTimeRemaining[app.currentPlayer] -= 1
    app.totalGameTime += 1 / app.stepsPerSecond

    for key in list(app.animatingMoves):
        app.animatingMoves[key] += 0.1
        if app.animatingMoves[key] >= 1:
            del app.animatingMoves[key]

    gameStageOnStepPlayer2(app)

    if not app.gameStage:
        return

    if app.turnTimeRemaining <= 0:
        toggleTurn(app)
        app.turnTimeRemaining = app.timePerTurn

    if app.totalTimeRemaining[app.currentPlayer] <= 0:
        app.timeExpired = True
        app.gameStage = False
        app.winnerPage = True

        if app.currentPlayer == "player1":
            app.winner = 'player2'
        else:
            app.winner = 'player1'

        updateKittenStats(app)

def gameStageOnStepPlayer2(app):
    if app.currentPlayer == 'player2':
        app.aiTimer += 1 / app.stepsPerSecond

        if app.vsEasyAI and app.aiTimer >= 1:
            makeEasyAIMove(app)
            app.aiTimer = 0
            return

        if app.vsMediumAI and app.aiTimer >= 1:
            makeMediumAIMove(app)
            app.aiTimer = 0
            return

        if app.vsHardAI and app.aiTimer >= 1:
            makeHardAIMove(app)
            app.aiTimer = 0
            return

def gameBoard(app):
    app.gameBoardWidth = 400
    app.gameBoardHeight = 400
    app.gameBoardRows = 19
    app.gameBoardCols = 19
    app.gameBoardTop = 75
    app.gameBoardLeft = 50
    app.cellBorderWidth = 2

    app.gameBoard = [
        [None] * app.gameBoardCols
        for row in range(app.gameBoardRows)
    ]

    app.boardLabelCenter = 50

def drawGameTimer(app):
    if app.timeExpired:
        if app.winner:
            drawLabel(f"{app.winner} wins!",
                      250, 250, size=30,
                      fill='red', bold=True,
                      font="monospace")

def drawPlayerTimers(app):
    drawLabel(f"{app.player1Username}",
              80, 40, size=16,
              fill="black", bold=True,
              font="monospace")

    if app.currentPlayer == 'player1':
        drawLabel(f"{int(app.turnTimeRemaining)}s",
                  150, 50, size=14,
                  fill='black', font="monospace")

    drawRect(10, 55, 100, 10, fill='red')
    drawRect(10, 55,
             app.totalTimeRemaining['player1'] / 1200 * 100,
             10, fill='green')

    drawCircle(60, 15, 10, fill='white', border='black')

    drawLabel(f"{app.player2Username}",
              400, 40, size=16,
              fill="black", bold=True,
              font="monospace", align='left')

    if app.currentPlayer == 'player2':
        drawLabel(f"{int(app.turnTimeRemaining)}s",
                  350, 50, size=14,
                  fill='black', font="monospace")

    drawRect(400, 55, 100, 10, fill='red')
    drawRect(400, 55,
             app.totalTimeRemaining['player2'] / 1200 * 100,
             10, fill='green')

    drawCircle(440, 15, 10, fill='black', border='white')

    if app.currentPlayer == 'player1':
        drawLabel("Current Turn!", 150, 65,
                  size=10, fill='black', font="monospace")
    else:
        drawLabel("Current Turn!", 350, 65,
                  size=10, fill='black', font="monospace")

def gameBoardDraw(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')

    drawRect(app.gameBoardLeft, app.gameBoardTop,
             app.gameBoardWidth, app.gameBoardHeight,
             fill='beige', border='black')

    drawGameBoardBorder(app)
    drawBoard(app)
    drawGameTimer(app)
    drawPlayerTimers(app)

    drawLabel('Gomeowku',
              250, app.boardLabelCenter - 30,
              size=45, fill='black',
              font="monospace",
              opacity=min(100, app.steps * 2))

    if app.steps % 100 < 50:
        drawLabel(f"{app.currentPlayer}'s Turn",
                  app.width // 2, 480,
                  size=14, fill='black',
                  font='monospace', bold=True)

def drawBoard(app):
    for row in range(app.gameBoardRows):
        for col in range(app.gameBoardCols):
            drawCell(app, row, col, app.gameBoard[row][col])

def drawCell(app, row, col, color):
    cellLeft, cellTop = getCellLeftTop(app, row, col)
    cellWidth, cellHeight = getCellSize(app)

    if (row + col) % 2 == 0:
        fillColor = rgb(222, 184, 135)
    else:
        fillColor = rgb(210, 180, 140)

    drawRect(cellLeft, cellTop, cellWidth, cellHeight,
             fill=fillColor, border='sienna', borderWidth=1)

    drawLine(cellLeft, cellTop,
             cellLeft + cellWidth, cellTop,
             fill='sienna', opacity=30)

    drawLine(cellLeft, cellTop,
             cellLeft, cellTop + cellHeight,
             fill='sienna', opacity=30)

    cx = cellLeft + cellWidth / 2
    cy = cellTop + cellHeight / 2
    radius = min(cellWidth, cellHeight) * 0.4

    if (row, col) in app.animatingMoves:
        progress = app.animatingMoves[(row, col)]
        radius = progress * min(cellWidth, cellHeight) * 0.4

    if color == 'player1':
        drawCircle(cx, cy, radius, fill='white', border='gray')
    elif color == 'player2':
        drawCircle(cx, cy, radius, fill='black', border='gray')

def getCellLeftTop(app, row, col):
    cellWidth, cellHeight = getCellSize(app)
    cellLeft = app.gameBoardLeft + col * cellWidth
    cellTop = app.gameBoardTop + row * cellHeight

    return cellLeft, cellTop

def getCellSize(app):
    cellWidth = app.gameBoardWidth / app.gameBoardCols
    cellHeight = app.gameBoardHeight / app.gameBoardRows

    return cellWidth, cellHeight

def drawGameBoardBorder(app):
    drawRect(app.gameBoardLeft, app.gameBoardTop,
             app.gameBoardWidth, app.gameBoardHeight,
             fill=None, border='black',
             borderWidth=2 * app.cellBorderWidth)

def gameAnimations(app):
    hoverStone(app, app.gameMouseX, app.gameMouseY)

def hoverStone(app, mouseX, mouseY):
    cellWidth, cellHeight = getCellSize(app)

    col = int((mouseX - app.gameBoardLeft) / cellWidth)
    row = int((mouseY - app.gameBoardTop) / cellHeight)

    if (
        0 <= row < app.gameBoardRows and
        0 <= col < app.gameBoardCols and
        app.currentPlayer == 'player1'
    ):
        if app.gameBoard[row][col] is None:
            cx = app.gameBoardLeft + col * cellWidth + cellWidth / 2
            cy = app.gameBoardTop + row * cellHeight + cellHeight / 2

            drawRect(app.gameBoardLeft + col * cellWidth,
                     app.gameBoardTop + row * cellHeight,
                     cellWidth, cellHeight,
                     fill=None, border='magenta',
                     borderWidth=1)

            drawCircle(cx, cy, cellWidth / 3,
                       fill=app.previousColor,
                       border='gray',
                       dashes=True,
                       opacity=70)

def stoneValues(app):
    if app.currentPlayer == 'player1':
        app.playerColor = 'white'
        app.previousColor = 'white'

    elif app.currentPlayer == 'player2':
        app.playerColor = 'black'
        app.previousColor = 'black'

def toggleTurn(app):
    if app.currentPlayer == 'player1':
        app.currentPlayer = 'player2'
    else:
        app.currentPlayer = 'player1'

    app.turnTimeRemaining = app.timePerTurn
    app.totalMoves += 1
    app.aiTimer = 0
    stoneValues(app)

def gameMousePress(app, mouseX, mouseY):
    if app.currentPlayer != 'player1':
        return

    cellWidth, cellHeight = getCellSize(app)
    col = int((mouseX - app.gameBoardLeft) / cellWidth)
    row = int((mouseY - app.gameBoardTop) / cellHeight)

    if (
        0 <= row < app.gameBoardRows and
        0 <= col < app.gameBoardCols and
        app.gameBoard[row][col] is None and
        not app.timeExpired
    ):
        app.gameBoard[row][col] = app.currentPlayer
        app.playerMoves[app.currentPlayer].add((row, col))
        app.animatingMoves[(row, col)] = 0

        if checkWin(app, app.gameBoard, row, col, app.currentPlayer):
            app.gameStage = False
            app.timeExpired = True
            app.winner = app.currentPlayer
            app.winnerPage = True
            updateKittenStats(app)
        else:
            toggleTurn(app)

def updateKittenStats(app):
    if not hasattr(app, 'player1Kitten'):
        return

    app.player1Kitten.gamesPlayed += 1

    if app.winner == 'player1':
        app.player1Kitten.wins += 1
    elif app.winner == 'player2':
        app.player1Kitten.losses += 1


###################### winner page ######################

def finalPageValues(app):
    app.totalGameTime = 0

def drawWinnerPage(app):
    drawRect(0, 0, app.width, app.height, fill='burlyWood')

    drawLabel(f"{app.winner} Wins!",
              app.width // 2, 60,
              size=30, bold=True,
              font="monospace")

    drawLabel(f"Total Moves: {app.totalMoves}",
              app.width // 2, 120,
              size=18, font="monospace")

    drawLabel(f"Total Time: {int(app.totalGameTime)} seconds",
              app.width // 2, 150,
              size=18, font="monospace")

    if hasattr(app, 'player1Kitten'):
        kitten = app.player1Kitten

        drawLabel(f"{kitten.name} (Player 1) Stats:",
                  app.width // 2, 180,
                  size=18, font="monospace")

        drawLabel(f"Level: {kitten.level()}",
                  app.width // 2, 200,
                  size=14, font="monospace")

        drawLabel(f"Wins: {kitten.wins} | Losses: {kitten.losses}",
                  app.width // 2, 220,
                  size=14, font="monospace")

        drawLabel(f"W/L Ratio: {kitten.winLossRatio()}",
                  app.width // 2, 240,
                  size=14, font="monospace")

    drawRect(150, 300, 200, 40,
             fill='lightgreen', border='black')

    drawLabel("Rematch", 250, 320,
              size=16, bold=True, font="monospace")

    drawRect(150, 360, 200, 40,
             fill='lightblue', border='black')

   drawRect(150, 360, 200, 40, fill='lightblue', border='black')
   drawLabel("Return to Litter Box", 250, 380, size=16, bold=True, 
          font="monospace")

def winnerPageMousePress(app, mouseX, mouseY):
    if 150 <= mouseX <= 350:
        if 300 <= mouseY <= 340:
            resetGame(app)

        elif 360 <= mouseY <= 400:
            app.starterPage = True
            app.opponentSelectPage = False
            app.gameStage = False
            app.settingsPage = False
            app.winnerPage = False
            app.paused = False

            app.totalMoves = 0
            app.totalGameTime = 0
            app.winner = None
            app.timeExpired = False

            app.vsEasyAI = False
            app.vsMediumAI = False
            app.vsHardAI = False

            gameStartPage(app)


###################### reset / main ######################

def resetGame(app):
    app.animatingMoves = {}
    app.totalMoves = 0
    app.totalGameTime = 0
    app.turnTimeRemaining = app.timePerTurn
    app.totalTimeRemaining = {
        'player1': 1200,
        'player2': 1200
    }

    app.currentPlayer = 'player1'
    app.aiTimer = 0
    app.timeExpired = False
    app.winner = None

    gameBoard(app)

    app.playerMoves = {
        'player1': set(),
        'player2': set()
    }

    app.winnerPage = False
    app.gameStage = True
    stoneValues(app)

def onAppStart(app): 
    app.titleScale = 1.0
    app.catFrameIndex = 0
    app.catFrameTimer = 0
    app.aiTimer = 0
    app.currentPlayer = 'player1'
    app.steps = 0 
    app.totalGameTime = 0
    app.stepsPerSecond = 10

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

    app.vsEasyAI = False
    app.vsMediumAI = False
    app.vsHardAI = False

    userIdentificationValues(app)
    settingsValues(app)
    gameStartPage(app)
    opponentPage(app)
    gameStagePage(app)

    app.gameStage = False

    app.player1Kitten = DiscordKitten("Player1", "white")
    app.kittenProfiles["Player1"] = app.player1Kitten

    app.player2Kitten = DiscordKitten("Player2", "black")
    app.kittenProfiles["Player2"] = app.player2Kitten

def onMousePress(app, mouseX, mouseY):
    if app.starterPage:
        gameStartPageOnMousePress(app, mouseX, mouseY)

    elif app.opponentSelectPage:
        opponentMousePress(app, mouseX, mouseY)

    elif app.gameStage:
        gameMousePress(app, mouseX, mouseY)

    elif app.settingsPage:
        settingsPageOnMousePress(app, mouseX, mouseY)

    elif app.winnerPage:
        winnerPageMousePress(app, mouseX, mouseY)

def onKeyPress(app, key):
    if app.starterPage:
        gameStartPageOnKeyPress(app, key)

    elif app.opponentSelectPage:
        opponentPageOnKeyPress(app, key)

    elif app.settingsPage:
        settingsOnKeyPress(app, key)

def redrawAll(app):
    if app.starterPage:
        gameStartPageDraw(app)

    elif app.opponentSelectPage:
        opponentPageDraw(app)

    elif app.gameStage:
        gameBoardDraw(app)
        gameAnimations(app)

    elif app.settingsPage:
        settingsPageDraw(app)

    elif app.winnerPage:
        drawWinnerPage(app)

def onStep(app):
    app.steps += 1

    if app.gameStage:
        gameStageOnStep(app)

    app.titleScale = 1.0 + 0.05 * math.sin(app.steps * 0.2)

def onMouseMove(app, mouseX, mouseY):
    if app.starterPage:
        playButtonHover(app, mouseX, mouseY)

    if app.gameStage:
        app.gameMouseX = mouseX
        app.gameMouseY = mouseY

def main():
    runApp(width=500, height=500)

main()
