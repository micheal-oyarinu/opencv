import cv2 as cv 
import numpy as np
img = cv.imread('images/cat.jpg')
grey = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
#blur = cv.GaussianBlur(grey, (7,7),5.0)
#contourd = cv.Canny(blur, 100,200)
#contour detection
#contour,hiherchy =cv.findContours(contourd, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
#print(f"howmany= {len(contour)}")#counts how many sha[es i have

#cv.imshow('grey', contourd)
#**another way to find contour
ret , thresh = cv.threshold(grey, 125,255, cv.THRESH_BINARY)
cv.imshow('tresh instead of canny', thresh)
contours,hiherchy =cv.findContours(thresh, cv.RETR_LIST, cv.CHAIN_APPROX_NONE)
print(f"howmany= {len(contours)}")#

cv.waitKey(0)