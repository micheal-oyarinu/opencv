import cv2 as cv
import matplotlib.pyplot as plt

# 1. Load your image in FULL COLOR (Do not use grayscale flag)
img = cv.imread('images/cat.jpg')

# 2. Set up our colors for the loop and graph lines
# OpenCV uses BGR order: 0 = Blue, 1 = Green, 2 = Red
channels = (0, 1, 2)
colors = ('b', 'g', 'r') 

plt.figure()
plt.title("Color Histogram")
plt.xlabel("Color Intensity Value (0-255)")
plt.ylabel("Number of Pixels")

# 3. The Loop: Calculate and plot each color channel one by one
for i, col in zip(channels, colors):
    # 'i' becomes 0, then 1, then 2
    # 'col' becomes 'b', then 'g', then 'r'
    hist = cv.calcHist([img], [i], None, [256], [0, 256])
    
    # Plot the line using the correct color ('b', 'g', or 'r')
    plt.plot(hist, color=col)
    plt.xlim([0, 256])

# 4. Show the final graph with all 3 lines layered together
plt.show()