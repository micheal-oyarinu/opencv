import cv2 as cv

# 1. Load the video file
video = cv.VideoCapture('videos/vid.mp4')

# 2. Get the total number of frames in the video
total_frames = int(video.get(cv.CAP_PROP_FRAME_COUNT))

# 3. Start our frame index pointer at the very last frame
frame_index = total_frames - 1

while frame_index >= 0:
    # 4. Force OpenCV to look at the specific frame number
    video.set(cv.CAP_PROP_POS_FRAMES, frame_index)
    
    # 5. Read that specific frame
    ret, frame = video.read()
    
    if not ret:
        break
        
    # 6. Show it
    cv.imshow('Reverse Video Playback', frame)
    
    # 7. Move backward by 1 frame for the next loop cycle
    frame_index -= 1
    
    if cv.waitKey(25) & 0xFF == ord('q'):
        break

video.release()
cv.destroyAllWindows()