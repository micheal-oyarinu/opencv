import numpy as np
import cv2 as cv

# 1. CREATE THE SCENARIO (A Red Landing Pad in a Green Field)
# Create a 400x400 blank image filled with solid Green grass color (BGR: B=0, G=150, R=0)
field_img = np.zeros((400, 400, 3), dtype="uint8")
field_img[:] = (0, 150, 0)

# Draw a solid Red Landing Pad circle in the exact center (BGR: B=0, G=0, R=255)
# Center coordinates: (200, 200), Radius: 60, Thickness: -1 (fills the circle)
cv.circle(field_img, (200, 200) , 60, (0, 0, 255), -1)


# 2. CREATE THE MASK (The Digital Sniper Scope)
# Start with a completely black canvas (single channel grayscale image)
mask = np.zeros((400, 400), dtype="uint8")

# Draw a solid White circle where we want our "gate" or "hole" to open up (White = 255)
# Note: We match the exact location and size of our landing pad
cv.circle(mask, (200, 200), 60, 255, -1)


# 3. APPLY THE BITWISE AND OPERATION
# We pass the green field image, and overlay the mask.
# Wherever the mask is 255, the color passes through. Wherever it's 0, it turns black.
isolated_target = cv.bitwise_and(field_img, field_img, mask=mask)


# 4. DISPLAY THE RESULTS
cv.imshow("1. Original Image (Field + Pad)", field_img)
cv.imshow("2. The Mask (Sniper Scope Hole)", mask)
cv.imshow("3. Output (Isolated Target Only)", isolated_target)

# Keep windows open until you press any key
cv.waitKey(0)
cv.destroyAllWindows()