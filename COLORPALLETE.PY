import cv2 as cv
import numpy as np

# 1. Create a dummy callback function for the trackbars
# OpenCV requires a function to run whenever a trackbar moves.
# Since we will read the trackbar values inside our loop, this function can stay empty!
def nothing(x):
    pass

# 2. Create a black canvas image (300 pixels high, 512 pixels wide, 3 color channels)
canvas = np.zeros((300, 512, 3), np.uint8)
 
# 3. Create a named window where our sliders and color will live
cv.namedWindow('Color Palette')

# 4. Create the 3 Trackbars for Blue, Green, and Red
# Arguments: ('Trackbar Name', 'Window Name', StartValue, MaxValue, CallbackFunction)
cv.createTrackbar('B', 'Color Palette', 0, 255, nothing)
cv.createTrackbar('G', 'Color Palette', 0, 255, nothing)
cv.createTrackbar('R', 'Color Palette', 0, 255, nothing)

print("Slide the bars to change colors! Press 'q' to exit.")

# 5. The Live Loop
while True:
    # Display our current canvas in the window
    cv.imshow('Color Palette', canvas)
    
    # Check if user pressed 'q' to quit
    if cv.waitKey(1) & 0xFF == ord('q'):
        break
        
    # Get the current positions of the three trackbars live
    b = cv.getTrackbarPos('B', 'Color Palette')
    g = cv.getTrackbarPos('G', 'Color Palette')
    r = cv.getTrackbarPos('R', 'Color Palette')
    
    # Paint the entire canvas with the chosen BGR values
    # [:] means select every single pixel on the canvas
    canvas[:] = [b, g, r]

# Cleanup windows when done
cv.destroyAllWindows()