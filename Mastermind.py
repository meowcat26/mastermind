''' computer chooses a code made of colors(white, green, red,purple,yellow,orange)
player guesses code
computer show if colors are correct.
for each color:
    white if color is correct but the placement is wrong
    red if both are correct
    nothing if none are true'''
'''design ui 
pick ui
do the code use random to generate code
ask what user thinks the code is
show if colors are correct
repeat until user gets it right or max tries'''

import PySimpleGUI as sg
import random
guessNum = 0
triesLeft = 12
colors = ['White', 'Green', 'Red', 'Purple', "Yellow", "Orange"]
answerCode = [random.choice(colors) for i in range(4)]
redPegs = 0
whitePegs = 0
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

# Create the window
window = sg.Window('Mastermind', layout)


# Display and interact with the Window using an Event Loop
while True:
    event, guess = window.read()
    # See if user wants to quit or window was closed
    if event == sg.WINDOW_CLOSED:
        break
    # Output a message to the window
    if event == "ENTER":
        guessNum += 1
        triesLeft -= 1
        if triesLeft == -1:
            window["OutofTries"].update("Sorry, you ran out of room and you lost.")
            break
        else:
            answerCodeC = answerCode.copy()
            guessList = [guess[f"c{i}"] for i in range(4)]
            redPegs = 0
            whitePegs = 0

            # calculate # of red pegs
            for j in range(4):
                if guessList[f"c{j}"] == answerCodeC[j]:
                    answerCodeC[j] = None
                    guessList[j] = None
                    redPegs += 1
                    
            # calculate # of white pegs
            for j in range(4):
                if guessList[f"c{j}"] is not None:
                    if guessList[f"c{j}"] in answerCodeC:
                        whitePegs += 1
                        answerCodeC[answerCodeC.index(guessList[j])] = None

                
            
            print(answerCode)
            window[f"results{guessNum}"].update(f"RESULTS: Red pegs: {redPegs} White pegs: {whitePegs}")
            if redPegs == 4:
                window["OutofTries"].update("You guessed the code correctly! Congratulations!")
                break
            else:
                window["TRIESLEFT"].update(f"Tries Left:{triesLeft}")
                window[f'-ENTERBUTTON-{guessNum}'].update(guess["c0"] + ' ' + guess["c1"] + ' ' + guess["c2"] + ' ' + guess["c3"])


# Finish up by removing from the screen
window.close()