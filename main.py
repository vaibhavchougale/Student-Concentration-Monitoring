import cv2
import mediapipe as mp
import math

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

blink_count = 0
blink = False

cap = cv2.VideoCapture(0)

def distance(p1, p2):
    return math.hypot(p1.x - p2.x, p1.y - p2.y)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    concentration = 100
    status = "Focused"
    color = (0, 255, 0)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:

            landmarks = face_landmarks.landmark

            # Blink Detection
            left = landmarks
            ear_left = (
                distance(left[LEFT_EYE[1]], left[LEFT_EYE[5]]) +
                distance(left[LEFT_EYE[2]], left[LEFT_EYE[4]])
            ) / (2 * distance(left[LEFT_EYE[0]], left[LEFT_EYE[3]]))

            right = landmarks
            ear_right = (
                distance(right[RIGHT_EYE[1]], right[RIGHT_EYE[5]]) +
                distance(right[RIGHT_EYE[2]], right[RIGHT_EYE[4]])
            ) / (2 * distance(right[RIGHT_EYE[0]], right[RIGHT_EYE[3]]))

            ear = (ear_left + ear_right) / 2

            if ear < 0.22:
                if not blink:
                    blink_count += 1
                    blink = True
            else:
                blink = False

            # Head Position
            nose = landmarks[1]
            left_face = landmarks[234]
            right_face = landmarks[454]
            chin = landmarks[152]
            forehead = landmarks[10]

            horizontal = "CENTER"
            vertical = "STRAIGHT"

            if nose.x < left_face.x + 0.25:
                horizontal = "LEFT"
            elif nose.x > right_face.x - 0.25:
                horizontal = "RIGHT"

            if nose.y < forehead.y + 0.20:
                vertical = "UP"
            elif nose.y > chin.y - 0.20:
                vertical = "DOWN"

            # Gaze Estimation
            left_iris = landmarks[468]
            gaze = "CENTER"

            if left_iris.x < landmarks[33].x + 0.02:
                gaze = "LEFT"
            elif left_iris.x > landmarks[133].x - 0.02:
                gaze = "RIGHT"

            # Concentration Score
            concentration = 100

            if horizontal != "CENTER":
                concentration -= 20

            if vertical != "STRAIGHT":
                concentration -= 20

            if gaze != "CENTER":
                concentration -= 20

            if concentration >= 70:
                status = "Focused"
                color = (0, 255, 0)
            else:
                status = "Distracted"
                color = (0, 0, 255)

            cv2.putText(frame, f"EAR: {ear:.2f}", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

            cv2.putText(frame, f"Blinks: {blink_count}", (20, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,0), 2)

            cv2.putText(frame, f"Gaze: {gaze}", (20, 120),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,255), 2)

            cv2.putText(frame, f"Head: {horizontal}", (20, 160),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)

            cv2.putText(frame, f"Vertical: {vertical}", (20, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)

            cv2.putText(frame, f"Concentration: {concentration}%", (20, 240),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

            cv2.putText(frame, f"Status: {status}", (20, 280),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
            cv2.imshow("Student Concentration Monitoring", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()