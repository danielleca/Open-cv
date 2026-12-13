import cv2
import mediapipe as mp
import numpy as np
import random
import math
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands = 1, min_detection_confidence = 0.7, min_tracking_confidence = 0.7
)
cap = cv2.VideoCapture(0)
WIDTH = 900
HEIGHT = 700
canvas = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
particles = []
colors = [
    (150, 75, 180),
    (170, 95, 205),
    (185, 115, 225),
    (205, 140, 240),
    (220, 165, 250),
    (235, 190, 255)
]
previous_x = None
previous_y = None
frame_count = 0
spiral_angle = 0
def create_particle(x, y):
    global spiral_angle
    spiral_angle += 0.35
    angle = spiral_angle = random.uniform(-0.7, 0.7)
    radius = random.unofrm(2, 18)
    offset_x = math.cos(angle) * radius
    offset_y = math.sin(angle) * radius
    particle = {
        "x":x + offset_x,
        "y":y + offset_y,
        "vx":random.uniform(-0.8, 0.8),
        "vy":random.uniform(-0.8, 0.8),
        "life":random.randint(35,65),
        "max_life":65,
        "size":random.choice([1, 2, 2, 3, 3]),
        "color":random.choice(colors),
        "angle":angle,
        "rotation":random.uniform(0.05, 0.15),
        "twinkle":random.uniform(0.7, 1.0)
    }
    particles.append(particle)
def update_particles():
    global canvas
    canvas[:] = (canvas * 0.91).astype(np.uint8)
    glow_layer = np.zeros_like(canvas)
    for particle in particles[:]:
        particle["angle"] += particle["rotation"]
        particle["x"] += particle["vx"] + math.cos(particle["angle"]) * 0.8
        particle["y"] += particle["vy"] + math.sin(particle["angle"]) * 0.8
        particle["life"] -= 1
        if particle["life"] <= 0:
            particles.remove(particle)
            continue
        x = int(particle["x"])
        y = int(particle["y"])
        if not (0 <= x < WIDTH and 0 <= y < HEIGHT):
            particles.remove(particle)
            continue
        x = int(particle["x"])
        y = int(particle["y"])
        if not (0 <= x < WIDTH and 0 <= y < HEIGHT):
            particles.remove(particle)
            continue
        fade = particle["life"] / particle["max_life"]
        size = max(1, int(particle["size"] * fade))
        color = particle["color"]
        cv2.circle(canvas, (x, y), size, tuple(int(c * fade) for c in color), -1)
        cv2.circle(
            glow_layer, (x,y), size + 3, tuple(int(c * fade * 0.65) for c in color), -1
        )
        if random.random() < 0.18:
            cv2.circle(canvas, (x,y), 1, (240, 220, 255), -1)
    glow_layer = cv2.GaussianBlur(glow_layer, (11, 11), 0)
    canvas[:] = cv2.addWeighted(canvas, 1.0, glow_layer, 0.45, 0)