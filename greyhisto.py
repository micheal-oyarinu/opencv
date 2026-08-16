import cv2 as cv
import matplotlib.pyplot as plt

# 1. Load your image in grayscale
img = cv.imread('images/cat.jpg', cv.IMREAD_GRAYSCALE)

# 2. Calculate the histogram data
# [img], channels=[0], mask=None, histSize=[256], ranges=[0, 256]
hist = cv.calcHist([img], [0], None, [256], [0, 256])

# 3. Plot it with matplotlib
plt.figure()
plt.title("Grayscale Histogram")
plt.xlabel("Brightness Value (0-255)")
plt.ylabel("Number of Pixels")
plt.plot(hist)
plt.xlim([0, 256])
plt.show()