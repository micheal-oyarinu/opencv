import cv2 as cv

# 1. Load the original image
img = cv.imread('images/cat.jpg')

# 2. STEP 1: Create the black ink outlines 
# Convert to grayscale and blur it to remove image noise
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
gray_blur = cv.medianBlur(gray, 5 )

# Use adaptive thresholding to detect sharp edges and invert to get clean black lines
edges = cv.adaptiveThreshold(gray_blur, 255, cv.ADAPTIVE_THRESH_MEAN_C, 
                             cv.THRESH_BINARY, 9, 9)

# 3. STEP 2: Smooth out the colors (The flat paint effect)
# Bilateral filter reduces colors while preserving main shapes
color = cv.bilateralFilter(img, 9, 300, 300)

# 4. STEP 3: Combine the ink lines with the smooth paint
# We use a bitwise AND to stamp the black edges onto our colored image
cartoon = cv.bitwise_and(color, color, mask=edges)

# Display the final masterwork!
cv.imshow('Cartoon Version', cartoon)
cv.waitKey(0)
cv.destroyAllWindows()