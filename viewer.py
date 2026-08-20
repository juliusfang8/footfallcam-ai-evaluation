import cv2

# Open the sample video
cap = cv2.VideoCapture("sample.mp4")

if not cap.isOpened():
    print("Error: Could not open the video.")
    exit()

# Read video properties
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

frame_number = 0
paused = False
current_frame = None


# Prints the XY coordinates when click on video
def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"Frame {frame_number} - Clicked coordinate: ({x}, {y})")

# Creates the video windows and connect mouse callback
cv2.namedWindow("Video Viewer")
cv2.setMouseCallback("Video Viewer", mouse_callback)


while True:

    # Read the next frame while the video is playing
    if not paused:
        ret, frame = cap.read()

        if not ret:
            break

        frame_number = int(cap.get(cv2.CAP_PROP_POS_FRAMES)) - 1
        current_frame = frame.copy()

    # Creates a copy for displaying the text wwithout modifying the original frame
    display_frame = current_frame.copy()

    # Displays the current frame number
    cv2.putText(
        display_frame,
        f"Frame: {frame_number}",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # Displays the playback controls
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

    # Wait indefinitely for input while paused
    # Otherwise, continue playing according to the video's FPS
    if paused:
        key = cv2.waitKey(0) & 0xFF
    else:
        key = cv2.waitKey(int(1000 / fps)) & 0xFF

    # Quit Video Viewer
    if key == ord("q"):
        break

    # Toggle play/pause
    elif key == ord(" "):
        paused = not paused

    # Move forward by one frame while paused
    elif key == ord("d") and paused:
        frame_number = min(frame_number + 1, total_frames - 1)

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()

        if ret:
            current_frame = frame.copy()

    # Move backward by one frame while paused
    elif key == ord("a") and paused:
        frame_number = max(frame_number - 1, 0)

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()

        if ret:
            current_frame = frame.copy()

# Release the video file and close the viewer window
cap.release()
cv2.destroyAllWindows()