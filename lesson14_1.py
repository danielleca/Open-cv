import cv2
import mediapipe as mp
import random
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(1)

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

            detected_gesture = detect_gesture(landmarks)

        
    if phase == "countdown" and not game_over:
        elapsed = time.time() - round_start
        remaining = countdown_time - int(elapsed)
        if elapsed >= countdown_time:
            if detected_gesture in choices:
                player_choice = random.choice(choices)
                result = decide_winner(player_choice, computer_choice)
                if result == "You Win!":
                    player_score += 1
                elif result == "Computer Wins!":
                    computer_score += 1
                phase = "result"
                result_time = time.time()
            else:
                round_start = time.time()
        else:
            draw_text(
                img, "Next Round In: " + str(remaining), 280, 300, 1.5, (0, 255, 255)
            )
    elif phase == "result":
        draw_text(img, "Your Choice: " + player_choice, 40, 250, 1, (0, 255, 0))
        draw_text(img, "Computer: "+ computer_choice,500, 250, 1, (255, 0, 0))
        draw_text(img, result, 300, 330, 1.3, (0, 255, 255))
        if player_score == 5:
            game_over = True
            phase = "game_over"
            result = "YOU ARE THE CHAMPION!"
        elif computer_score == 5:
            game_over = True
            phase = "game_over"
            result = "COMPUTER WINS THE GAME!"
        elif time.time() - result_time >= 2.5:
            phase = "countdown"
            round_start = time.time()
            player_choice = "None"
            computer_choice = "none"
    if game_over:
        draw_text(img, result, 170, 220, 1.3, (0, 255, 0))
        draw_text(img, "Press R to Restart", 280, 400, 1, (255, 255, 255))
    cv2.rectangle(img, (20, 20), (880, 150), (40, 40, 40), -1)
    draw_text(img, "ROCK PAPER SCISSORS", 230, 65, 1.2, (255, 255, 255))
    draw_text(img, "PLAYER: " +str(player_score), 130, 115, 0.9, (0, 255, 0))
    draw_text(img, "COMPUTER: " + str(computer_score), 530, 115, 0.9, (255, 100, 100))
    if phase == "countdown" and not game_over:
            draw_text(img, "Show: " + detected_gesture, 40, 530, 0.8, (255, 255, 0))
            if detected_gesture == "Unknown":
                draw_text(
                    img, "Show Rock, Paper, or Scissors", 40, 570, 0.6, (255, 255, 255)
                )
    draw_text(img, "R = Restart Game", 650, 530, 0.6, (255, 255, 255))
    draw_text(img, "Q = Quit", 650,570, 0.6, (255, 255, 255))
    cv2.imshow("Rock Paper Scissors Game", img)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
            break
    elif key == ord("r"):
            restart_game()
cap.release()
hands.close()
cv2.destroyAllWindows()