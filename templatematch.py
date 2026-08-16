import cv2 as cv
import numpy as np

# 1. Load the images in color (BGR)
main_image = cv.imread('images/cat.jpg')
template = cv.imread('images/temp.jpg')

# 2. Convert to Grayscale (The Brightness numbers)
main_gray = cv.cvtColor(main_image, cv.COLOR_BGR2GRAY)
template_gray = cv.cvtColor(template, cv.COLOR_BGR2GRAY)

# 3. Slide the template and do the math (Top Half / Bottom Half formula)
# cv.TM_CCOEFF_NORMED tells it to use the exact Pearson correlation math we did
result_table = cv.matchTemplate(main_gray, template_gray, cv.TM_CCOEFF_NORMED)

# 4. Scan the result table to find the absolute highest score (Max Peak)
min_val, max_val, min_loc, max_loc = cv.minMaxLoc(result_table)

# Get the width and height of your template to calculate the bottom-right corner
h, w = template_gray.shape

# 5. Check if the score is good enough (Threshold)
threshold = 0.80 
if max_val >= threshold:
    print(f"Match found! Confidence score: {max_val:.2f}") 
    # Calculate the bottom-right coordinate
    top_left = max_loc
    bottom_right = (top_left[0] + w, top_left[1] + h)
    # 6. Draw the green box over the matching pixels on the original color image
    cv.rectangle(main_image, top_left, bottom_right, (0, 255, 0), 2)
    
    # Show the final result
    cv.imshow('Found Template', main_image)
    cv.waitKey(0)
    cv.destroyAllWindows()
else:
    print(f"No match found. Highest score was only: {max_val:.2f}")