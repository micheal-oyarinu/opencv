import cv2 as cv
#video_capture = cv.VideoCapture('videos/vid.mp4')
video_capture = cv.VideoCapture(0)

# function for resinglg my imaeg
def rescale(frames, scale=0.5):
    hight = int(frames.shape[1] * scale)
    width = int(frames.shape[0] * scale)
    dimeantion = (hight, width)
    return cv.resize(frames, dimeantion, interpolation= cv.INTER_AREA)     
#checking if camera i sallowed 
if not video_capture.isOpened():
    print('you need to opeb your camera ')
    exit()
#looping through my video frames 
while True:
    istrue, frame = video_capture.read()
    if not  istrue :#check if my camera can collect my feed (frames)
        print('file ended / no file path')
        break
    resized = rescale(frame)#claling the func
    cv.imshow('original size', frame)
    cv.imshow('resized frames', resized)
    key = cv.waitKey(20) & 0xFF
    if key == 255:
        pass
    elif key == ord('q'):
            print('Quitting live feed...')
            break
    else:
        print('you need to press "q" to quit ')
video_capture.release()
cv.destroyAllWindows()