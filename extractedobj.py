import cv2 as cv

video = cv.VideoCapture(0) # Open live webcam

while True:
    ret, frame = video.read()
    if not ret:
        break
        
    # Coordinates for our target object
    x1, y1 = 100, 50
    x2, y2 = 300, 250
    
    # 1. Extract/Crop the object BEFORE drawing the green box 
    # (Otherwise your cropped image will have a green border baked into it!)
    extracted_object = frame[y1:y2, x1:x2]
    
    # 2. Draw the rectangle on the main frame so we can see our target area
    cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
    
    # 3. Show both windows!
    cv.imshow("Main Video Feed", frame)
    cv.imshow("Extracted Object (ML Input)", extracted_object)
    
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv.destroyAllWindows()