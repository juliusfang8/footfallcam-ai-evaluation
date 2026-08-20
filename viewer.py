import cv2

cap = cv2.VideoCapture("sample.mp4")

if not cap.isOpened():
    print("Error: Could not open the video.")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

frame_number = 0
paused = False
current_frame = None


# This function runs whenever you click the mouse
def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Frame {frame_number} - Clicked coordinate: ({x}, {y})")


cv2.namedWindow("Video Viewer")
cv2.setMouseCallback("Video Viewer", mouse_callback)


while True:

    # Only read a new frame when video is playing
    if not paused:
        ret, frame = cap.read()

        if not ret:
            break

        frame_number = int(cap.get(cv2.CAP_PROP_POS_FRAMES)) - 1
        current_frame = frame.copy()

    # Make a copy so our text doesn't permanently alter the frame
    display_frame = current_frame.copy()

    cv2.putText(
        display_frame,
        f"Frame: {frame_number}",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.putText(
        display_frame,
        "SPACE: Pause | A: Back | D: Forward | Q: Quit",
        (30, 700),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )

    cv2.imshow("Video Viewer", display_frame)

    # While paused, wait indefinitely for a key
    if paused:
        key = cv2.waitKey(0) & 0xFF
    else:
        key = cv2.waitKey(int(1000 / fps)) & 0xFF

    # Quit
    if key == ord("q"):
        break

    # Pause / play
    elif key == ord(" "):
        paused = not paused

    # Forward one frame
    elif key == ord("d") and paused:
        frame_number = min(frame_number + 1, total_frames - 1)

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()

        if ret:
            current_frame = frame.copy()

    # Backward one frame
    elif key == ord("a") and paused:
        frame_number = max(frame_number - 1, 0)

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()

        if ret:
            current_frame = frame.copy()


cap.release()
cv2.destroyAllWindows()