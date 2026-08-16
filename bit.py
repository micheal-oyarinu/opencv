import cv2 as cv
import numpy as np
img = cv.imread('images/cat.jpg')
blank = np.zeros((800,800), dtype=np.uint8)
recta = cv.rectangle(blank.copy(), (30,30), (370,370), 255, -1)# need copy so if i run another shape i wont see the rec 
circles = cv.circle(blank.copy(), (200,200), 200, 255, -1)
cv.imshow('blnsk', recta)
cv.imshow('blnhk', circles)
#bitwise
an = cv.bitwise_and(recta, circles)
cv.imshow('andlogic',an)
ord = cv.bitwise_or(recta, circles)
cv.imshow('orlogic',ord)
xor = cv.bitwise_xor(recta, circles)
cv.imshow('xorlogic',xor)
nots = cv.bitwise_not(recta, circles)
cv.imshow('notlogic',nots)
cv.waitKey(0)
cv.destroyAllWindows()