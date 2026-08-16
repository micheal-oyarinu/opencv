import cv2
import numpy as np

# 1. Start the webcam
cap = cv2.VideoCapture(0)

# 2. Setup SimpleBlobDetector parameters
params = cv2.SimpleBlobDetector_Params()

# Filter by Area (Adjust minArea if your dots are too small or big)
params.filterByArea = True
params.minArea = 100
params.maxArea = 5000

# Filter by Circularity (Make sure they are round)
params.filterByCircularity = True
params.minCircularity = 0.7

# Filter by Convexity and Inertia (Helps ignore irregular shapes)
params.filterByConvexity = False
params.filterByInertia = True
params.minInertiaRatio = 0.5

# 3. Create the detector with our parameters
detector = cv2.SimpleBlobDetector_create(params)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Step 1: Detect blobs (dots) in the frame
    keypoints = detector.detect(frame)

    # Step 2: Draw red circles around detected dots
    # cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS ensures the circle matches the size of the dot
    frame_with_dots = cv2.drawKeypoints(frame, keypoints, np.array([]), (0, 0, 255),
                                        cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    # Print how many dots it sees to the terminal
    if len(keypoints) > 0:
        print(f"Dots detected: {len(keypoints)}")

    # Display the result
    cv2.imshow("Live Dot Detection", frame_with_dots)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()