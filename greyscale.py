import cv2 as cv 
import numpy as np
img = cv.imread('images/cat.jpg')
grey = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('original', img)
print('original', img.shape)
print('grey', grey.shape)
cv.imshow('grey', grey)
cv.waitKey(0)
cv.destroyAllWindows()