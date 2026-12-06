import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands = 2,
    min_detection_confidence = 0.7,
    min_tracking_confidence = 0.7
)

cap = cv2.VideoCapture(1)

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            finger_tips = [8, 12, 16, 20]

            fingers = []
            
            for tip in finger_tips:

                if landmarks[tip].y < landmarks[tip -2].y:
                    fingers.append(1)
                else:
                    fingers.append(0)

            if landmarks[4].x < landmarks[3].x:
                fingers.append(1)
            else:
                fingers.append(0)

            total_fingers = fingers.count(1)

            if total_fingers == 0:
                gesture = "Fist"
            
            elif  total_fingers == 1:
                gesture = "One Finger"

            elif  total_fingers == 2:
                gesture = "Peace Sign"

            elif  total_fingers == 3:
                gesture = "Three Fingers"

            elif  total_fingers == 4:
                gesture = "Four Fingers"

            elif  total_fingers == 5:
                gesture = "Open Palm"

            cv2.putText(
                img,
                gesture,
                (50, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 255, 0),
                3
            )
            cv2.putText(
                img,
                "Fingers: "+str(total_fingers),
                (50, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2
            )
    cv2.imshow("Hand Gesture Recognition", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()