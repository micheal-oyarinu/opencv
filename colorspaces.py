import cv2 as cv 
import numpy as np
import matplotlib.pyplot as plt
img = cv.imread('images/cat.jpg')
#bgr to greyscale
grey = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# bgr to hsv
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
#bgr to l*a*b
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
#bgr to rgb 
rgb = cv.cvtColor(img,cv.COLOR_BGR2RGB )
#hsv to bgr
hsv_bgr = cv.cvtColor(hsv, cv.COLOR_HSV2BGR)
cv.imshow('hsv_bgr', hsv_bgr)
######### using matplot also sice defualt matplot is rgb already 
plt.imshow(rgb )
plt.show()

cv.waitKey(0)
cv.destroyAllWindows()