import cv2 as cv
import numpy as np

# 1. Load the color image
img = cv.imread('.png')

# 2. Convert from BGR color space to HSV color space
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)

# 3. Set your color thresholds (Example: Detecting shades of BLUE)
# HSV ranges in OpenCV: H: 0-180, S: 0-255, V: 0-255
lower_blue = np.array([90, 50, 50])     # Darker, faded blue limit
upper_blue = np.array([130, 255, 255])  # Bright, pure blue limit

# 4. Check every pixel: if it's in range, make it white (255). If not, black (0).
mask = cv.inRange(hsv, lower_blue, upper_blue)

# 5. Clean up small background noise spots (Optional but helpful)
kernel = np.ones((5, 5), np.uint8)
mask = cv.morphologyEx(mask, cv.MORPH_OPEN, kernel)

# 6. Trace the outer edges of the white shapes (Contours)
contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

# 7. Loop through the shapes found and draw a box around the largest one
if contours:
    # Find the largest colored blob by area
    largest_contour = max(contours, key=cv.contourArea)
    
    # Get the bounding box coordinates of that blob
    x, y, w, h = cv.boundingRect(largest_contour)
    
    # 8. Draw a blue rectangle around the detected color object on the original image
    cv.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv.putText(img, "Target Color Found", (x, y - 10), cv.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

# Show the results
cv.imshow('Original Detection', img)
cv.imshow('Color Mask', mask)
cv.waitKey(0)
cv.destroyAllWindows()