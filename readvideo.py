import cv2 as cv
videos = cv.VideoCapture('videos/vid.mp4')
while True:
    istrue, frames = videos.read()
    if not istrue:
        print("Video has ended or file could not be found.")
        break
    cv.imshow('video',frames )
    if cv.waitKey() & 0xFF==ord('d'):
        break
  
videos.release()
cv.destroyAllWindows()