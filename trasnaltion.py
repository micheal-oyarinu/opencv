import cv2 as cv 
import numpy as np
img = cv.imread('images/cat.jpg')
#function for translation 
def translate(img, tx , ty):
    tranmath = np.float32([[1,0,tx],[0,1,ty]])#matrix formula 
    get_dim = (img.shape[1], img.shape[0])#get original dim
    return cv.warpAffine(img,tranmath, get_dim )# create void and retain original image dim
transletd = translate(img, -120, -100)#call the function 
cv.imshow('trnalsted', transletd)
cv.waitKey(0)
cv.destroyAllWindows()