import cv2 as cv
import numpy as np

img = cv.imread('images/cat.jpg')

def rotate(img, angle):
    # 1. Grab your flipped dimensions just like today!
    width, height = img.shape[1], img.shape[0]
    
    # 2. Find the exact center point to spin around
    center = (width // 2, height // 2)
    
    # 3. OpenCV calculates the complex math matrix for you
    # (Center point, Angle of rotation, Scale size)
    rot_matrix = cv.getRotationMatrix2D(center, angle, 1.0)
    
    # 4. Paint the canvas box using warpAffine
    return cv.warpAffine(img, rot_matrix, (width, height))

# Spin the cat 45 degrees counter-clockwise
rotated_cat = rotate(img, 45)

cv.imshow('Rotated Cat', rotated_cat)
cv.waitKey(0)
cv.destroyAllWindows() 