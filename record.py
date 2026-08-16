import cv2 as cv 
#crete livedata feed 
capture = cv.VideoCapture(0)
#default details 
width = int(capture.get(cv.CAP_PROP_FRAME_WIDTH))#width
height = int(capture.get(cv.CAP_PROP_FRAME_HEIGHT))#height
fps = int(capture.get(cv.CAP_PROP_FPS))# frames per second
if fps == 0:
    fps = 30# default camers fps is 0 set it up to 30 
#video compress to mp4 format
compress = cv.VideoWriter_fourcc(*'mp4v')
stich = cv.VideoWriter('vdieo_record.mp4', compress,fps, (width, height))
if not capture.isOpened():
    print('pls turn on your camera')
    exit()
while True:
    is_true, frame = capture.read()
    if  not is_true:
        print('filepath denied/video ended!')
        break
    #edit
    flips = cv.flip(frame, 1)
    #now show our record to hard drive 
    stich.write(flips)
    cv.imshow('normal live', frame)
    cv.imshow('recording view', flips)
    if cv.waitKey(1) & 0xFF== ord('q'):
        print('feed done......')
        break
capture.release()
stich.release()
cv.destroyAllWindows()