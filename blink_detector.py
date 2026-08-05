import math

def distance(p1, p2):
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def eye_aspect_ratio(landmarks, eye_points):
    vertical1 = distance(landmarks[eye_points[1]], landmarks[eye_points[5]])
    vertical2 = distance(landmarks[eye_points[2]], landmarks[eye_points[4]])
    horizontal = distance(landmarks[eye_points[0]], landmarks[eye_points[3]])

    ear = (vertical1 + vertical2) / (2.0 * horizontal)
    return ear