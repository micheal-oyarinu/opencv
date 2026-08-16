import cv2 as cv

videos = cv.VideoCapture('videos/vid.mp4')

while True:
    istrue, frames = videos.read()
    
    if not istrue:
        print("Video has ended or file could not be found.")
        break
        
    cv.imshow('video', frames)
    
    # Grab the keypress once
    key = cv.waitKey(20) & 0xFF
    
    # 1. If they pressed nothing, just keep playing smoothly
    if key == 255:
        pass
        
    # 2. If they press 'd', stop the video
    elif key == ord('d'):
        print("You pressed d! Closing...")
        break
        
    # 3. If they press 'q' (your other letter!), stop the video too
    elif key == ord('q'):
        print("You pressed q! Closing...")
        break
        
    # 4. If they hit ANY other letter, give them the warning
    else:
        print("Incorrect key! You need to press 'd' or 'q' to quit.")

videos.release()
cv.destroyAllWindows()