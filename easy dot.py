import cv2

# 1. Turn on webcam
cap = cv2.VideoCapture(0)

# 2. Create a basic dot detector (uses standard default rules)
detector = cv2.SimpleBlobDetector_create()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 3. Scan the frame for dots
    dots = detector.detect(frame)

    # 4. Draw red circles on top of the dots we found
    frame_with_circles = cv2.drawKeypoints(frame, dots, None, (0, 0, 255), 
                                           cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    # 5. Show it on screen
    cv2.imshow("Easy Dot Detection", frame_with_circles)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()