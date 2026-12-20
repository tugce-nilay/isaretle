"""Ortak özellik çıkarma: MediaPipe el noktaları -> 63 sayılık vektör."""
import cv2
import numpy as np
import mediapipe as mp

mp_hands = mp.solutions.hands


def create_hands(static=True, conf=0.2):
    return mp_hands.Hands(static_image_mode=static, max_num_hands=1,
                          min_detection_confidence=conf)


def landmarks_to_vector(hand_landmarks):
    """21 noktayı bilek noktasına göre hizalar ve ölçekler (63 sayı)."""
    pts = np.array([[l.x, l.y, l.z] for l in hand_landmarks.landmark])
    pts = pts - pts[0]
    scale = np.abs(pts).max()
    if scale > 0:
        pts = pts / scale
    return pts.flatten()


def pad_to_square(img, margin=0.25):
    """Görüntüyü kareye tamamlar ve etrafına siyah boşluk ekler."""
    h, w = img.shape[:2]
    s = max(h, w)
    p = int(margin * s)
    top = (s - h) // 2 + p
    left = (s - w) // 2 + p
    return cv2.copyMakeBorder(img, top, s - h - (s - h) // 2 + p,
                              left, s - w - (s - w) // 2 + p,
                              cv2.BORDER_CONSTANT, value=(0, 0, 0))


def extract_from_bgr(image_bgr, hands):
    """Görüntüden vektör döndürür, el bulunamazsa None."""
    rgb = cv2.cvtColor(pad_to_square(image_bgr), cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)
    if not result.multi_hand_landmarks:
        return None
    return landmarks_to_vector(result.multi_hand_landmarks[0])
