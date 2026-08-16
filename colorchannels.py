import cv2 as cv 
import numpy as np 
img = cv.imread('images/channels.jpg')
cv.imshow('img', img)
#splitting color channels 
b,g,r = cv.split(img)#split convert each layer entirely to grey scale
cv.imshow('blue', b)
cv.imshow('green', g)
cv.imshow('red', r)
#print(img.shape)
#print(b.shape)
#print(g.shape)
#print(r.shape)
# convert the grayscale to the  rgb form 
merged = cv.merge([r,g,b])
cv.imshow('merge_reveri hahah ', merged)
cv.waitKey(0)
cv.destroyAllWindows()  