import cv2 as cv
import os
import time

# 1. Load both Face and Eye detection models
face_detector = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_detector = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_eye.xml')

# 2. Start the webcam
webcam = cv.VideoCapture(0)

if not os.path.exists('distraction_proof'):
    os.makedirs('distraction_proof')

# Tracking variables to prevent flooding your hard drive with pictures
distracted_counter = 0
last_save_time = 0

print("Focus Assistant Active... Press 'q' on the window to quit.")

while True:
    is_true, frame = webcam.read()
    if not is_true:
        break

    clean_screenshot = frame.copy()
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    # Detect the face box first
    faces = face_detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    
    face_found = False
    eyes_found = False
    face_coords = None

    for (x, y, w, h) in faces:
        face_found = True
        face_coords = (x, y, w, h)
        
        # Draw green tracking box for the face
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Crop the gray face area because eyes are always INSIDE the face box
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        
        # Look for eyes inside the face region
        eyes = eye_detector.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=10, minSize=(30, 30))
        
        # If we see at least one or two eyes, flag them as found
        if len(eyes) >= 1:
            eyes_found = True
            for (ex, ey, ew, eh) in eyes:
                # Draw small blue boxes around your eyes
                cv.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)

    # LOGIC CHECK: If a face is present but eyes are gone, you are looking down/distracted
    if face_found and not eyes_found:
        distracted_counter += 1
        
        # If you are looking down for more than ~10 frames straight (roughly 1-2 seconds)
        if distracted_counter > 15:
            # Flash big red warning text on screen
            cv.putText(frame, "DISTRACTED! PUT PHONE AWAY", (30, 60), 
                       cv.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)
            
            current_time = time.time()
            # Only save a picture once every 5 seconds so your folder doesn't explode
            if current_time - last_save_time > 5 and face_coords is not None:
                fx, fy, fw, fh = face_coords
                distracted_face = clean_screenshot[fy:fy+fh, fx:fx+fw]
                
                filename = f"distraction_proof/caught_{int(current_time)}.jpg"
                cv.imwrite(filename, distracted_face)
                print(f" [CAUGHT]: Phone usage detected! Snapshot saved to {filename}")
                last_save_time = current_time
    else:
        # Reset counter if you look back up at the screen
        distracted_counter = 0
        if face_found:
            cv.putText(frame, "FOCUSED", (30, 60), cv.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
      
    # Show live stream window
    cv.imshow('AI Focus Assistant', frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

webcam.release()
cv.destroyAllWindows()