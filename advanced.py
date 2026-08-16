import cv2 as cv

# 1. Connect to your Mac's built-in FaceTime HD camera (0)
cap = cv.VideoCapture(0)

# Check if the webcam opened correctly
if not cap.isOpened():
    print("Error: Could not open the webcam. Check your Mac's privacy settings!")
    exit()

print("Webcam is live! Press 'q' on your keyboard to quit.")

# 2. Start an infinite loop to capture live frames frame-by-frame
while True:
    # Capture the current frame
    is_true, frame = cap.read()
    
    # If the camera stops sending data, break the loop
    if not is_true:
        print("Failed to grab live frame.")
        break
        
    # 3. Display your live face in a window called 'My Live Webcam'
    cv.imshow('My Live Webcam', frame)
    
    # 4. Wait 1 millisecond for a key press. If 'q' is pressed, exit the loop!
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

# 5. Clean up time
cap.release()          # Turns off your webcam hardware (green light goes off)
cv.destroyAllWindows()  # Closes the desktop GUI window