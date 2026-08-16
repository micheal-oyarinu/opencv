import cv2 as cv
import numpy as np

# 1. Load the original color image
# Replace 'images/cat.jpg' with the actual path to your image file
img = cv.imread('images/cat.jpg')

if img is None:
    print("Error: Could not open or find the image. Check your file path!")
    exit()

# 2. Convert to Grayscale
# Blends BGR channels into a single 2D matrix of brightness values
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# 3. Apply Gaussian Blur
# Smooths out erratic pixel numbers to erase fake cliffs (noise)
# (5, 5) is the kernel size; 0 lets OpenCV auto-calculate Sigma
blurred = cv.GaussianBlur(gray, (5, 5), 0)

# 4. Run Canny Edge Cascade
# Searches for the steepest brightness jumps (gradients)
# 100 is the low rejection threshold; 200 is the high VIP threshold
edges = cv.Canny(blurred, 100, 200)

# 5. Create a Dilation Kernel
# A 3x3 square grid of ones that acts as our bold marker
kernel = cv.getStructuringElement(cv.MORPH_RECT, (3, 3))

# 6. Dilate the Edges
# Slides the kernel across the edge map, expanding white pixels into their neighbors
dilated = cv.dilate(edges, kernel, iterations=1)

# 7. Display the step-by-step matrix transformations
cv.imshow('1. Original Image', img)
cv.imshow('2. Grayscale Matrix', gray)
cv.imshow('3. Blurred Matrix (Noise Reduced)', blurred)
cv.imshow('4. Canny Edges (Thin Outlines)', edges)
cv.imshow('5. Dilated Edges (Bold Outlines)', dilated)

# Keep the windows open until you press any key on your keyboard
cv.waitKey(0)
cv.destroyAllWindows()