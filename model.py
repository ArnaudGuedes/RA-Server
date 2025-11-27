import mediapipe as mp
import cv2
import numpy as np
import json

# Inicializa MediaPipe
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils  # Para desenhar
mp_drawing_styles = mp.solutions.drawing_styles  # Estilos de desenho

pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    enable_segmentation=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

def process_pose(image_bytes):

    nparr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)


    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


    results = pose.process(image_rgb)


    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style()
        )

        # Extrai coordenadas
        #important_indices = [0, 11, 12, 13, 14, 15, 16, 23, 24, 25, 26, 27, 28]
        keypoints = []
        # for i in important_indices:
        #     landmark = results.pose_landmarks.landmark[i]
        #     keypoints.append([landmark.x, landmark.y, landmark.z])
        for landmark in results.pose_landmarks.landmark:
             keypoints.append([landmark.x, landmark.y, landmark.z])


        # cv2.imshow('MediaPipe Pose', image)
        # cv2.waitKey(1)

        return json.dumps({"keypoints": keypoints})
    else:
        # cv2.imshow('MediaPipe Pose', image)
        # cv2.waitKey(1)
        return json.dumps({"keypoints": []})