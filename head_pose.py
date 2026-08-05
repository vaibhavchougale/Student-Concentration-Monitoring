import cv2

def get_head_direction(landmarks):

    nose = landmarks[1]
    left_face = landmarks[234]
    right_face = landmarks[454]
    forehead = landmarks[10]
    chin = landmarks[152]

    # Horizontal direction
    center_x = (left_face.x + right_face.x) / 2

    if nose.x < center_x - 0.03:
        horizontal = "LEFT"
    elif nose.x > center_x + 0.03:
        horizontal = "RIGHT"
    else:
        horizontal = "CENTER"

    # Vertical direction
    center_y = (forehead.y + chin.y) / 2

    if nose.y < center_y - 0.03:
        vertical = "UP"
    elif nose.y > center_y + 0.03:
        vertical = "DOWN"
    else:
        vertical = "STRAIGHT"

    return horizontal, vertical