import cv2
import numpy as np
from scipy.ndimage import zoom


def find_face(frame):
    cascadePath = "Data/haarcascade_frontalface_default.xml"
    faceCascade = cv2.CascadeClassifier(cascadePath)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=10,
            minSize=(100, 100),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
    return gray, faces


def standardize(gray, face, coefficients):
    (x, y, w, h) = face
    v_cut = int(coefficients[0] * w)
    h_cut = int(coefficients[1] * h)
    original_face = gray[y+v_cut:y+h, x+h_cut:x-h_cut+w]
    
    standardized_face = zoom(original_face, (64. / original_face.shape[0], 
                                           64. / original_face.shape[1]))
    standardized_face = standardized_face.astype(np.float32)

    standardized_face /= 255.0
    
    return standardized_face


def is_smiling(face, clf):
    return clf.predict((face.ravel()).reshape(1, -1))