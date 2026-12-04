import cv2
import mediapipe as mp
import numpy as np

width=1280
height=720

#rackets
racketWidth=20
racketHeight=200

x1 = 0
x2 = racketWidth
global racket1YPos
racket1YPos = int(height/2)

x3=int(width-racketWidth)
x4=width
global racket2YPos
racket2YPos = int(height/2)

#ball
ballPosX = int(width/2)
ballPosY = int(height/2)

ballSpeedX = 15
ballSpeedY = 15

ballRadius = 25

isGamePlay = True
player1Points = 0
player2Points = 0

#hand detection
class Hand:
    def __init__(self):
        self.handData = mp.solutions.hands.Hands(False, 2, 1, .5, .5)
        self.mpDraw = mp.solutions.drawing_utils

    def Mark(self, frame):
        global racket1YPos
        global racket2YPos
        results = self.handData.process(frame)
        if results.multi_hand_landmarks != None:        
            for handLandmark, handType in zip(results.multi_hand_landmarks, results.multi_handedness):
                hand = []
                for landmark in handLandmark.landmark:
                    hand.append((int(landmark.x*width), int(landmark.y*height)))
                currentHand = handType.classification[0].label
                if racketHeight/2 <=  hand[8][1] <= height-racketHeight/2:
                    if currentHand == "Left":               
                        racket2YPos=hand[8][1] # setup right hand 
                    if currentHand == "Right":
                        racket1YPos=hand[8][1] # setup left hand

cam=cv2.VideoCapture(0, cv2.CAP_DSHOW)

cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))

hand = Hand()
cv2.namedWindow("dashboard")

while True:
    ignore, frame = cam.read()
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    hand.Mark(frameRGB)
                
    #player 1 racket
    cv2.rectangle(frame, (x1, int(racket1YPos - (racketHeight/2))), (x2, int(racket1YPos + (racketHeight/2))), (255, 0, 0), -1)

    #player 2 racket
    cv2.rectangle(frame, (x3, int(racket2YPos-(racketHeight/2))), (x4, int(racket2YPos+(racketHeight/2))), (0, 0, 255), -1)

    cv2.circle(frame, (int(ballPosX), int(ballPosY)), ballRadius, (0, 255, 0), -1)
    ballPosX+= ballSpeedX
    ballPosY+= ballSpeedY

    if (ballPosY <= ballRadius) or (ballPosY >= (height-ballRadius)):
        ballSpeedY*=(-1)

    if isGamePlay:
        if ballPosX <= (ballRadius+racketWidth):
            if (racket1YPos-racketHeight/2 <= ballPosY <= racket1YPos+racketHeight/2):
                ballSpeedX*=(-1)
                print("Player 1 pass")
                player1Points+= 1
            else:
                print("player 1 out")
                isGamePlay=False

        if ballPosX >= (width-(ballRadius+racketWidth)):
            if (racket2YPos-racketHeight/2 <= ballPosY <= racket2YPos+racketHeight/2):
                ballSpeedX*=(-1)
                print("Player 2 pass")
                player2Points+= 1
            else:
                print("player 2 out")
                isGamePlay=False

    dashboard = np.zeros([600, 400, 3], dtype=np.uint8)
    dashboard[:,:] = (255, 255, 255)
    cv2.putText(dashboard, "Game Points", (100, 20), cv2.FONT_HERSHEY_COMPLEX, .8, (0, 0, 0), 1)
    cv2.rectangle(dashboard, (0, 80), (200, 140), (255, 0, 0), -1)
    cv2.rectangle(dashboard, (200, 80), (400, 140), (0, 0, 255), -1)
    cv2.putText(dashboard, str(player1Points), (20, 200), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 0), 2)
    cv2.putText(dashboard, str(player2Points), (220, 200), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 0), 2)

    if not isGamePlay:
        cv2.putText(dashboard, "Game Over", (100, 400), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 3)
        cv2.putText(dashboard, "Pres q for quite", (100, 450), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)
        cv2.putText(dashboard, "Pres r for Restart the Game", (100, 500), cv2.FONT_HERSHEY_PLAIN, 1, (0, 0, 0), 1)

        if player1Points > player2Points:
            cv2.putText(frame, f"Plyer 1 Win, Total Points {player1Points}", (400, 100), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
        elif player2Points > player1Points:
            cv2.putText(frame, f"Plyer 2 Win, Total Points {player2Points}", (400, 100), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 2)
        else:
            cv2.putText(frame, f"Draw Each one {player2Points} Points", (400, 100), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)


    cv2.moveWindow('dashboard', 1920, 0)
    cv2.imshow('dashboard', dashboard)

    cv2.imshow('game', frame)    

    pressedKey = cv2.waitKey(1) & 0xFF

    if pressedKey == ord('q'):
        break
    if pressedKey == ord("r"):
        isGamePlay=True
        player1Points=0
        player2Points=0
        ballPosY=int(height/2)
        ballPosX=int(width/2)

cam.release()