import cv2 as cv 
image = cv.imread('images/cat.jpg')
def rescale(frame, scale= 0.05):
    hight = int(frame.shape[1] * scale)
    width = int(frame.shape[0] * scale)
    dim = (hight, width)
    return cv.resize( frame, dim, interpolation= cv.INTER_AREA  )
resized_img = rescale(image, scale=0.5)
cv.imshow('original image', image)
cv.imshow('resized image', resized_img)
cv.waitKey(0)
cv.destroyAllWindows()