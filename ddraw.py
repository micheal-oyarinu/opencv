import cv2 as cv
import numpy as np
#creating my own blank image
blank_img = np.zeros((800,800,3) ,dtype=np.uint8)
cv.imshow('blank/black', blank_img)
blank_img[400:500,100:200,] = [128,0,128]
cv.imshow('purple', blank_img)
#reactangle
cv.rectangle(blank_img, (50, 50), (500,600), (0,255,0), thickness=3)
cv.imshow('rec', blank_img)
img = cv.imread('images/cat.jpg')
cv.imshow('cat',img)
cv.waitKey(0)
cv.destroyAllWindows()