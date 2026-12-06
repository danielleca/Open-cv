import cv2
import mediapipe as mp
import random
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

WIDTH = 900
HEIGHT  = 600

player_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

player_choice = "None"
computer_choice = "None"

result = "Get Ready!"

game_over = False
phase = "countdown"

round_start = time.time()
countdown_time = 5
result_time = 0

def detect_gesture(landmarks):

    finger_tips = [8, 12, 16, 20]

    fingers = []

    for tip in finger_tips:

        if landmarks[tip].y < landmarks[tip-2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    
    if fingers == [0, 0, 0, 0]:
        return "Rock"
    
    elif fingers == [1, 1, 1, 1]:
        return "Paper"
    
    elif fingers == [1, 1, 0, 0]:
        return "Scissors"
    
    else:
        return "Unknown"
    
def decide_winner(player, computer):
    if player == computer:
        return "Draw"
    
    elif (
        (player == "Rock" and computer == "Scissors")
        or (player == "Paper" and computer == "Rock")
        or (player == "Scissors" and computer == "Paper")
    ):
        return "You Win!"
    else:
        return "Computer Wins!"
    
def draw_text(img, text, x, y, size, color):

    cv2.putText(img, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, size, color, 2)

def restart_game():

    global player_score
    global computer_score
    global player_choice
    global computer_choice
    global result
    global game_over
    global phase
    global round_start

    player_score = 0
    computer_score = 0
    player_choice = "None"
    computer_choice = "None"
    result = "Get Ready!"
    game_over = False
    phase = "countdown"
    round_start = time.time()
while True:
    success, img = cap.read()
    if not success:
        break
    img = cv2.flip(img,1)
    img = cv2.resize(img, (WIDTH, HEIGHT))
    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)
    detected_gesture = "None"
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            landmarks = hand_landmarks.landmark

            detected_gesture = detected_gesture(landmarks)