import cv2 as cv

img = cv.imread('images/cat.jpg', cv.IMREAD_GRAYSCALE)

# Apply the Edge Cascade (Canny)
# 100 = Low Threshold
# 200 = High Threshold
edges = cv.Canny(img, 100, 200)

cv.imshow('Cat Edge Cascade Matrix', edges)
cv.waitKey(0)
cv.destroyAllWindows()