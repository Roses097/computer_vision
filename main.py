import cv2
import mediapipe as mp
import time
from math import sqrt, atan2, radians, sin, cos
import numpy as np
from numpy import interp as map
import subprocess
import threading



screen = np.zeros((500, 800, 3), dtype=np.uint8)
cv2.putText(
    screen,
    "Which camera would you like to use ?",
    (200, 300),
    cv2.FONT_HERSHEY_PLAIN,
    2,
    (255,100,100),
    1
)


# Initialise MediaPipe Hands et les outils de dessin
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
cap.set(3,720)
cap.set(4, 720)



def fingerUp(hand_landmarks):
    tip = [8, 12, 16, 20]
    knucle = [6, 10, 14, 18]

    fingerState = [0,0,0,0]
    for finger in range(len(fingerState)):
        if hand_landmarks.landmark[tip[finger]].y < hand_landmarks.landmark[knucle[finger]].y:
            fingerState[finger] = 1
        else:
            fingerState[finger] = 0
    return fingerState



def fingerDistance(lm1, lm2):
    distance = sqrt( (lm2.x - lm1.x)**2 + (lm2.y - lm1.y)**2)

    return distance

def convertCoo(landmark, h, w):
    coo =  (int(landmark.x * w), int(landmark.y * h))
    return coo


def fingerAngle(lm1,lm2):
    angle = atan2((lm2.y - lm1.y), (lm2.x - lm1.x))

    return angle


def set_volume(vol):
    subprocess.run(["osascript", "-e", f"set volume output volume {vol}"], capture_output=True)



def imageUp(a, jpg, window):
    image = cv2.imread(f"{jpg}.jpg")
    print(f"{jpg}.jpg")
    cv2.namedWindow("image", cv2.WINDOW_NORMAL)
    cv2.imshow("image", image)
    cv2.waitKey(1)
    cv2.moveWindow("image", 900, 0)
    cv2.resizeWindow("image", 500, 500)



def drawSphere(img, center, radius):
    for angle in range(0,360,30):
        r = abs(int(radius * sin(radians(angle))))
        offset_y = int(radius * cos(radians(angle)))
        cv2.circle(
            img,
            (center[0], center[1] + offset_y),
            r,
            (200,100,170),
            3
            )






def main():

    displayMode = True
    volumeMode = False
    last_update = 0
    sphereMode = False

    with mp_hands.Hands(
        max_num_hands = 2,
        min_detection_confidence = 0.5,
        min_tracking_confidence = 0.5,
    ) as hands:
        while True:
            attempt = 0
            success, img = cap.read()

            while not success and attempt < 5:
                time.sleep(0.2)
                success, img = cap.read()
                attempt += 1

            if not success:
                print("Failed to read frame")

            img = cv2.flip(img,1) #tourne limage pour correspondre a effet mirroir
            h, w, _ = img.shape
            rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb)

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:

                    mp_draw.draw_landmarks(
                        img,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                    )

                    #pour display noms des doigts, initianilisation des points avec les noms
                    fingertips = {
                        "Thumb" : {"landmark" : hand_landmarks.landmark[4], "id" : 4},
                        "Index" : {"landmark" : hand_landmarks.landmark[8], "id" : 8},
                        "Middle" : {"landmark" : hand_landmarks.landmark[12], "id" : 12},
                        "Ring" : {"landmark" : hand_landmarks.landmark[16], "id" : 16},
                        "Pinky" : {"landmark" : hand_landmarks.landmark[20], "id" : 20}
                    }

                    if displayMode:
                        displayType = fingertips.items()
                    else:
                        displayType = enumerate(hand_landmarks.landmark)
                            


                
                    for name, data in displayType:

                        if displayMode:
                            landmark = data["landmark"]
                        else:
                            landmark = data

                        x, y = int(landmark.x * w), int(landmark.y * h)
                        cv2.putText(
                            img,
                            str(name),
                            (x, y - 10),
                            cv2.FONT_HERSHEY_PLAIN,
                            2,
                            (255,255,255),
                            1
                        )
                
                
                a = fingerUp(hand_landmarks)
                print(a)
                
                match a:
                    case [1,1,0,0]:
                        imageUp(a, "spie", "Spie")

                    case [1,0,0,0]:
                        imageUp(a, "cat1", "Cat")

                    case _ :
                        cv2.destroyWindow("image")
                
                
                    
                
                if volumeMode:
                    dist = fingerDistance(hand_landmarks.landmark[8], hand_landmarks.landmark[4])
                    volume = int(map(dist, [0.02, 0.33], [0, 100]))
                    print(volume)

                    if (time.time() - last_update) > 0.1:
                        last_update = time.time()
                        threading.Thread(target=set_volume, args=(volume,)).start()

                if sphereMode:
                    drawSphere(img, convertCoo(hand_landmarks.landmark[9], w, h), fingerDistance(hand_landmarks.landmark[8], hand_landmarks.landmark[4]) * w)


            cv2.imshow("Image", img)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('t'):
                displayMode = not displayMode
                print(displayMode)
            if key == ord('v'):
                volumeMode = not volumeMode
                print(volumeMode)
            if key == ord('s'):
                sphereMode = not sphereMode
                print(sphereMode)
            if key == ord('q'):
                break


    cap.release()
    cv2.destroyAllWindows()

    

if __name__ == "__main__":
    main()