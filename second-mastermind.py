''' player chooses a code made of colors(white, green, red,purple,yellow,orange)
computer guesses code
player shows if colors are correct.
for each color:
    white if color is correct but the placement is wrong
    red if both are correct
    nothing if none are true'''
'''design ui 
input code using option menus
ask what computer thinks the code is
player responds if colors are correct
repeat until computer gets it right or max tries'''

import PySimpleGUI as sg
import random
guessNum = 0
triesLeft = 12
colors = ['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"]
answerCode = [random.choice(colors) for i in range(4)]
redPegs = 0
whitePegs = 0
guessList = []
guessListC = guessList.copy()
nextGuess = []
correctCode = []
possibleColors = ['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"]



# Define the window's contents
layout = [[sg.Text(size=(40,1), key='TRIESLEFT')],

          [sg.Text(size=(40,1), key='-ENTERBUTTON-1'), sg.Text(size=(40,1), key = "results1")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-2'), sg.Text(size=(40,1), key = "results2")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-3'), sg.Text(size=(40,1), key = "results3")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-4'), sg.Text(size=(40,1), key = "results4")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-5'), sg.Text(size=(40,1), key = "results5")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-6'), sg.Text(size=(40,1), key = "results6")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-7'), sg.Text(size=(40,1), key = "results7")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-8'), sg.Text(size=(40,1), key = "results8")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-9'), sg.Text(size=(40,1), key = "results9")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-10'), sg.Text(size=(40,1), key = "results10")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-11'), sg.Text(size=(40,1), key = "results11")],
          [sg.Text(size=(40,1), key='-ENTERBUTTON-12'), sg.Text(size=(40,1), key = "results12")],
          [sg.Text(size=(40,1), key='OutofTries')],
          [sg.OptionMenu(['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"], default_value='White', key='c0'),
           sg.OptionMenu(['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"], default_value='White', key='c1'),
           sg.OptionMenu(['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"], default_value='White', key='c2'),
           sg.OptionMenu(['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"], default_value='White', key='c3'),
           sg.Button('ENTER')],
        ]


def gamedone():
    global guessNum, triesLeft
    guessNum += 1
    triesLeft -= 1
    if triesLeft == -1:
        window["OutofTries"].update("Sorry, you ran out of room and you lost.")
        return False
def update_ui(answerCode, redPegs,whitePegs):
    """

    :param answerCode:  user selected code
    :param redPegs: feedback
    :param whitePegs:
    :return:
    """
    print(answerCode)
    window[f"results{guessNum}"].update(f"RESULTS: Red pegs: {redPegs} White pegs: {whitePegs}")
    if redPegs == 4:
        sg.popup("You guessed the code correctly! Congratulations!")
        return False
    else:
        window["TRIESLEFT"].update(f"Tries Left:{triesLeft}")
        window[f'-ENTERBUTTON-{guessNum}'].update(
            guess["c0"] + ' ' + guess["c1"] + ' ' + guess["c2"] + ' ' + guess["c3"])


def manual_stratagy(event, guessNum,triesLeft,guessList,redPegs,whitePegs):

    if event == "ENTER":
        guessList = [guess[f"c{i}"] for i in range(4)]
        return guessList
    else:
        return None
        answerCodeC = answerCode.copy()
        guessList = [guess[f"c{i}"] for i in range(4)]
        redPegs = 0
        whitePegs = 0
        guessListC = guessList.copy()

        # calculate # of red pegs
        for j in range(4):
            if guessList[j] == answerCodeC[j]:
                answerCodeC[j] = None
                guessList[j] = None
                redPegs += 1

        # calculate # of white pegs
        for k in range(4):
            if guessList[k] is not None:
                if guessList[k] in answerCodeC:
                    whitePegs += 1
                    answerCodeC[answerCodeC.index(guessList[k])] = None


    return True

def feedback_giver(thecode):
    '''

    :param thecode: the code you give function to give feedback on.
    :return: the red peg # and the white peg #
        '''
    redpegs = 0
    whitepegs = 0

    answerCodeC = answerCode.copy()
    guessList = [guess[f"c{i}"] for i in range(4)]
    guessListC = guessList.copy()

    for j in range(4):
        if guessList[j] == thecode[j]:
            thecode[j] = None
            guessList[j] = None
            redpegs += 1

    # calculate # of white pegs
    for k in range(4):
        if guessList[k] is not None:
            if guessList[k] in thecode:
                whitepegs += 1
                thecode[thecode.index(guessList[k])] = None
    return redpegs, whitepegs




def step2(redPegs,whitePegs,possibleColors):
    if redPegs == 0 and whitePegs == 0:
        for i in guessListC:
            possibleColors[possibleColors.index(guessListC[i])] = None
        nextGuess[0] = possibleColors[0]
        nextGuess[1] = possibleColors[0]
        nextGuess[2] = possibleColors[1]
        nextGuess[3] = possibleColors[1]

def step3(redPegs,whitePegs,possibleColors,slotNum):
    if redPegs > 0:
        initialRP = redPegs
        initialWP = whitePegs
        nextColor = possibleColors[random.randint(0, 5)]
        previousColor = nextGuess[random.randint(0,3)]
        nextGuess[nextGuess.index(previousColor)]= nextColor
        if initialRP == redPegs:
            #zero info gained
            if whitePegs == initialWP:
                if whitePegs == 0:
                    #not in code
                    possibleColors[possibleColors.index(nextColor)] = None
                    #Else, there is no info gained.
            elif whitePegs > initialWP:
                #the new color is in the code so remove the previous color from possible color list.
                possibleColors[possibleColors.index(previousColor)] = None
            elif whitePegs < initialWP:
                #the new color is not in the code and remove it from possible color list
                possibleColors[possibleColors.index(nextColor)] = None
        elif redPegs > initialRP:
            #solved that position (is the new color).
            correctCode[nextGuess.index(nextColor)] = nextColor
        elif redPegs < initialRP:
            #solved that position (is the previous color).
            correctCode[nextGuess.index(nextColor)] = previousColor


def automomus_strat(event,redPegs,whitePegs):
    """

    :param event:
    :param redPegs:
    :param whitePegs:
    :return: selected code (then we can call update ui to update the ui)
    """
    if redPegs<0 and whitePegs<0:
        #first move
        #select position (1) should be a global
        #pick random color among available options (possibleColors)
    else:
        #step2 or 3
        ...
    #set the guess ui input option menu to selected code
    return selectedcode
# Create the window
window = sg.Window('Mastermind', layout)

# Display and interact with the Window using an Event Loop
while True:
    event, guess = window.read()
    # See if user wants to quit or window was closed
    if event == sg.WINDOW_CLOSED:
        break
    # Output a message to the window

    # 0) check if game is done
    # 1) call auto/manual
    # 2) if strategy returned a code
    # 3)  feedback
    # 4)   update ui

# Finish up by removing from the screen
window.close()