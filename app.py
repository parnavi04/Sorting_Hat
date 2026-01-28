import cv2
import mediapipe as mp
import numpy as np
import math
import time
import pygame

# ---------------- INITIALIZE PYGAME MIXER ----------------
pygame.mixer.init()

thinking_sound = pygame.mixer.Sound("assets/thinking.wav")
reveal_sound = pygame.mixer.Sound("assets/reveal.wav")

thinking_playing = False
reveal_played = False

# ---------------- QUIZ STATE ----------------
current_q = 0
quiz_done = False
reveal = False
reveal_time = None
final_house = None

saved = False
freeze = False

houses = {
    "Gryffindor": 0,
    "Slytherin": 0,
    "Ravenclaw": 0,
    "Hufflepuff": 0
}

house_styles = {
    "Gryffindor": {"color": (0, 0, 255), "crest": "assets/gryffindor.png"},
    "Slytherin": {"color": (0, 255, 0), "crest": "assets/slytherin.png"},
    "Ravenclaw": {"color": (255, 0, 0), "crest": "assets/ravenclaw.png"},
    "Hufflepuff": {"color": (0, 215, 255), "crest": "assets/hufflepuff.png"},
}

question_pools = {
    "courage": [
        {
            "question": "A situation feels risky but important. You:",
            "options": [
                ("A", "Jump in without hesitation", "Gryffindor"),
                ("B", "Assess risks before acting", "Ravenclaw"),
                ("C", "Turn the risk to your advantage", "Slytherin"),
                ("D", "Support someone else taking the lead", "Hufflepuff"),
            ]
        },
        {
            "question": "People admire you most when you:",
            "options": [
                ("A", "Stand up despite fear", "Gryffindor"),
                ("B", "Solve complex problems", "Ravenclaw"),
                ("C", "Win against odds", "Slytherin"),
                ("D", "Stay loyal in tough times", "Hufflepuff"),
            ]
        },
        {
            "question": "You witness someone being treated unfairly, but intervening may backfire. You:",
            "options": [
                ("A", "Step in immediately", "Gryffindor"),
                ("B", "Look for a smart way to expose it", "Ravenclaw"),
                ("C", "Use the situation strategically", "Slytherin"),
                ("D", "Support the victim quietly", "Hufflepuff"),
            ]
        },
        {
            "question": "Fear usually makes you:",
            "options": [
                ("A", "Act faster", "Gryffindor"),
                ("B", "Think harder", "Ravenclaw"),
                ("C", "Plan smarter", "Slytherin"),
                ("D", "Seek reassurance", "Hufflepuff"),
            ]
        },
        {
            "question": "You feel most alive when you are:",
            "options": [
                ("A", "Facing a challenge head-on", "Gryffindor"),
                ("B", "Solving a difficult puzzle", "Ravenclaw"),
                ("C", "Outsmarting competition", "Slytherin"),
                ("D", "Helping someone succeed", "Hufflepuff"),
            ]
        }

    ],

    "logic": [
        {
            "question": "You prefer decisions that are:",
            "options": [
                ("A", "Bold and instinctive", "Gryffindor"),
                ("B", "Well-researched", "Ravenclaw"),
                ("C", "Strategically beneficial", "Slytherin"),
                ("D", "Fair to everyone involved", "Hufflepuff"),
            ]
        },
        {
            "question": "When learning something new, you:",
            "options": [
                ("A", "Learn by doing", "Gryffindor"),
                ("B", "Study deeply", "Ravenclaw"),
                ("C", "Focus on usefulness", "Slytherin"),
                ("D", "Learn with others", "Hufflepuff"),
            ]
        },
        {
            "question": "When others panic, you tend to:",
            "options": [
                ("A", "Take charge", "Gryffindor"),
                ("B", "Analyze the situation", "Ravenclaw"),
                ("C", "Look for leverage", "Slytherin"),
                ("D", "Calm everyone down", "Hufflepuff"),
            ]
        },
        {
            "question": "You trust decisions that are:",
            "options": [
                ("A", "Driven by instinct", "Gryffindor"),
                ("B", "Backed by logic", "Ravenclaw"),
                ("C", "Strategically optimal", "Slytherin"),
                ("D", "Morally sound", "Hufflepuff"),
            ]
    },
    {
        "question": "Knowledge is most valuable when it:",
        "options": [
            ("A", "Helps protect others", "Gryffindor"),
            ("B", "Explains the world", "Ravenclaw"),
            ("C", "Gives influence", "Slytherin"),
            ("D", "Brings people together", "Hufflepuff"),
        ]
    }

    ],

    "values": [
        {
            "question": "Breaking rules is acceptable when:",
            "options": [
                ("A", "Someone is in danger", "Gryffindor"),
                ("B", "The rule is flawed", "Ravenclaw"),
                ("C", "It helps you succeed", "Slytherin"),
                ("D", "It protects people you care about", "Hufflepuff"),
            ]
        },
        {
            "question": "You feel most uncomfortable when:",
            "options": [
                ("A", "People are treated unfairly", "Gryffindor"),
                ("B", "Logic is ignored", "Ravenclaw"),
                ("C", "You lack control", "Slytherin"),
                ("D", "Someone feels left out", "Hufflepuff"),
            ]
        },
        {
            "question": "You would sacrifice success if it meant:",
            "options": [
                ("A", "Protecting someone", "Gryffindor"),
                ("B", "Preserving truth", "Ravenclaw"),
                ("C", "Avoiding weakness", "Slytherin"),
                ("D", "Staying loyal", "Hufflepuff"),
            ]
        },
        {
            "question": "You judge people mostly by their:",
            "options": [
                ("A", "Bravery", "Gryffindor"),
                ("B", "Intelligence", "Ravenclaw"),
                ("C", "Ambition", "Slytherin"),
                ("D", "Kindness", "Hufflepuff"),
            ]
        },
        {
            "question": "If forced to choose, you value more:",
            "options": [
                ("A", "Doing what’s right", "Gryffindor"),
                ("B", "Doing what makes sense", "Ravenclaw"),
                ("C", "Doing what works", "Slytherin"),
                ("D", "Doing what helps others", "Hufflepuff"),
            ]
        }

    ],
    "ambition": [
    {
        "question": "Success feels best when it is:",
        "options": [
            ("A", "Earned through risk", "Gryffindor"),
            ("B", "Earned through skill", "Ravenclaw"),
            ("C", "Earned through strategy", "Slytherin"),
            ("D", "Shared with others", "Hufflepuff"),
        ]
    },
    {
        "question": "You dislike being underestimated because:",
        "options": [
            ("A", "It challenges your courage", "Gryffindor"),
            ("B", "It ignores your intellect", "Ravenclaw"),
            ("C", "It limits your influence", "Slytherin"),
            ("D", "It feels unfair", "Hufflepuff"),
        ]
    }
]

    
}


# ---------------- MEDIAPIPE ----------------
mp_face = mp.solutions.face_detection
face_detection = mp_face.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.6
)

cap = cv2.VideoCapture(0)

# ---------------- LOAD HAT ----------------
hat = cv2.imread("assets/sorting_hat.png", cv2.IMREAD_UNCHANGED)
if hat is None:
    raise FileNotFoundError("sorting_hat.png not found")
if hat.shape[2] == 3:
    hat = cv2.cvtColor(hat, cv2.COLOR_BGR2BGRA)

frame_count = 0

# ---------------- LOAD CRESTS ----------------
crests = {}
for house, data in house_styles.items():
    crest = cv2.imread(data["crest"], cv2.IMREAD_UNCHANGED)
    if crest is not None and crest.shape[2] == 3:
        crest = cv2.cvtColor(crest*0.25, cv2.COLOR_BGR2BGRA)
    crests[house] = crest

#----------random question selection----------
import random

def generate_quiz():
    selected_questions = []

    # Pick 1 question from 3 different traits
    traits = random.sample(list(question_pools.keys()), 3)

    for trait in traits:
        selected_questions.append(random.choice(question_pools[trait]))

    return selected_questions

questions = generate_quiz()

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_detection.process(rgb)

    # ----------- FACE + HAT -----------
    if results.detections:
        for detection in results.detections:
            bbox = detection.location_data.relative_bounding_box

            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            bw = int(bbox.width * w)
            face_center_x = x + bw // 2

            hat_width = int(bw * 1.5)
            hat_height = int(hat_width * hat.shape[0] / hat.shape[1])
            resized_hat = cv2.resize(hat, (hat_width, hat_height))

            frame_count += 1
            tilt = math.sin(frame_count * 0.08) * 5
            bob = math.sin(frame_count * 0.05) * 6

            y1 = max(0, y - hat_height + 10 + int(bob))
            x1 = int(face_center_x - hat_width // 2 + tilt)
            x1 = max(0, min(x1, w - hat_width))
            y2 = y1 + hat_height
            x2 = x1 + hat_width

            if x2 <= w and y2 <= h:
                alpha_hat = resized_hat[:, :, 3] / 255.0
                for c in range(3):
                    frame[y1:y2, x1:x2, c] = (
                        alpha_hat * resized_hat[:, :, c] +
                        (1 - alpha_hat) * frame[y1:y2, x1:x2, c]
                    )

    # ----------- QUIZ UI -----------
    if not quiz_done:
        q = questions[current_q]

        cv2.putText(frame, q["question"], (30, 45),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        y_offset = 85
        for opt in q["options"]:
            cv2.putText(frame, f"{opt[0]}. {opt[1]}", (40, y_offset),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 2)
            y_offset += 30

        cv2.putText(frame, "Press on keyboard",
                    (30, y_offset + 15),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (150, 150, 150), 2)

    # ----------- INPUT HANDLING -----------
    key = cv2.waitKey(1) & 0xFF

    if not quiz_done and key in [ord('a'), ord('b'), ord('c'), ord('d')]:
        choice = chr(key).upper()
        for opt in questions[current_q]["options"]:
            if opt[0] == choice:
                houses[opt[2]] += 1
        current_q += 1
        if current_q >= len(questions):
            quiz_done = True
            reveal_time = time.time()

    # ----------- THINKING PHASE -----------
    if quiz_done and not reveal:
        if not thinking_playing:
            thinking_sound.play(-1)
            thinking_playing = True

        cv2.putText(frame, "Hmm... very tricky indeed...",
                    (30, 45),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)

        if time.time() - reveal_time > 3:
            reveal = True
            final_house = max(houses, key=houses.get)

    #--------- Hat bias (small randomness)-----------
    houses[random.choice(list(houses.keys()))] += 1

    # ----------- REVEAL PHASE -----------
    if reveal and not reveal_played:
        thinking_sound.stop()
        reveal_sound.play()
        reveal_played = True

    if reveal:
        if not freeze:
            frozen_frame = frame.copy()
            freeze = True

        frame = frozen_frame

        style = house_styles[final_house]
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, h), style["color"], -1)
        frame = cv2.addWeighted(overlay, 0.15, frame, 0.85, 0)

        cv2.putText(frame, final_house,
                    (w // 2 - 140, h // 2 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.6, style["color"], 4)

        # Crest
        crest = crests.get(final_house)
        if crest is not None:
            ch, cw, _ = crest.shape
            scale = 0.35   # 🔥 bigger crest (try 0.35–0.45)
            crest = cv2.resize(crest, (int(cw * scale), int(ch * scale)))

            cx = w // 2 - crest.shape[1] // 2
            cy = h // 2 + 10   # slightly higher so it feels balanced


            if cy + crest.shape[0] < h:
                alpha = crest[:, :, 3] / 255.0
                for c in range(3):
                    frame[cy:cy+crest.shape[0], cx:cx+crest.shape[1], c] = (
                        alpha * crest[:, :, c] +
                        (1 - alpha) * frame[cy:cy+crest.shape[0], cx:cx+crest.shape[1], c]
                    )

        cv2.putText(frame, "Press S to save",
                    (30, h - 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (220, 220, 220), 2)
        
        cv2.putText(
            frame,
            "Press R to re-sort",
            (30, h - 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (220, 220, 220),
            2
        )


    # ----------- SAVE ON USER ACTION -----------
    if reveal and key == ord('s') and not saved:
        cv2.imwrite(f"sorting_result_{final_house}.png", frame)
        saved = True

    if saved:
        cv2.putText(frame, "Saved!",
                    (w - 120, h - 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (180, 255, 180), 2)
        

    # ----------- REPLAY / RESET -----------
    if key == ord('r'):
        # Reset quiz
        current_q = 0
        quiz_done = False
        reveal = False
        reveal_time = None
        final_house = None

        # Reset states
        saved = False
        freeze = False
        reveal_played = False
        thinking_playing = False

        # Stop sounds
        thinking_sound.stop()

        # Reset scores
        for house in houses:
            houses[house] = 0
        
        questions = generate_quiz()



    cv2.imshow("The Sorting Ceremony", frame)

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()
