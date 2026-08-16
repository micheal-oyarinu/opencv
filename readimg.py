import cv2 as cv
img = cv.imread('images/cat.jpg')# read my image and see it 
print(img.shape)# tells me the shape of my image 
cv.imshow('cat', img) # now it shows my image with a window label
cv.waitKey(0)#  it keeps showng my image until i press any key in my keayboard 

