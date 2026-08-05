import math

# Left iris landmarks
LEFT_IRIS = [474, 475, 476, 477]

# Right iris landmarks
RIGHT_IRIS = [469, 470, 471, 472]


def get_gaze_direction(landmarks, w, h):
    # Left eye corners
    left_corner = landmarks[33]
    right_corner = landmarks[133]

    # Iris center
    iris = landmarks[468]

    # Convert normalized coordinates to pixels
    lx = left_corner.x * w
    rx = right_corner.x * w
    ix = iris.x * w

    ratio = (ix - lx) / (rx - lx)

    if ratio < 0.35:
        return "LEFT"
    elif ratio > 0.65:
        return "RIGHT"
    else:
        return "CENTER"