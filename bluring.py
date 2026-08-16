import cv2 as cv 
import numpy as np
img = cv.imread('images/cat.jpg')
blur  = cv.GaussianBlur(img,(7,7), 9.0)
cv.imshow('blur', blur)
cv.waitKey(0)
cv.destroyAllWindows()