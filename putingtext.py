import cv2 as cv
import numpy as np
#creating my own blank image
blank_img = np.zeros((800,800,3) ,dtype=np.uint8)
cv.putText(blank_img, 'whatdoing', (250,250), cv.FONT_HERSHEY_TRIPLEX, 1.0, (255,0,0), 2)
cv.imshow('put text', blank_img)
cv.waitKey(0)
cv.destroyAllWindows()