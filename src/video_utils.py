import cv2 as cv
import os 
from utils import ensure_folder_exists

def play_video(input_video):
    # Open video
    cap = cv.VideoCapture(input_video)
    if not cap.isOpened():
        print(f"Error: Could not open video: {input_video}")
        return

    while cap.isOpened():
        # Read frames in order
        ret, frame = cap.read()

        # If frame is read correctly ret is True
        if not ret:
            print("Can't recieve frame (stream end?). Exiting...")
            break

        # Show video on the screen
        cv.imshow("Video player", frame)

        # Close the video when 'q' is pressed
        if cv.waitKey(25) == ord('q'):
            break

    cap.release()
    cv.destroyAllWindows()

def extract_frames(input_video, output_folder):
    # Open video
    cap = cv.VideoCapture(input_video)
    if not cap.isOpened():
        print(f"Error: Could not open video: {input_video}")
        return
    
    count = 0
    while cap.isOpened():
        # Read frames in order
        ret, frame = cap.read()

        # If frame is read correctly ret is True
        if not ret:
            print("Can't recieve frame (stream end?). Exiting...")
            break

        ensure_folder_exists(output_folder)

        # Save frames as images
        image_path = os.path.join(output_folder, f"frame_{count:04d}.jpg")
        cv.imwrite(image_path, frame)

        # Increase count
        count += 1

    cap.release()
    cv.destroyAllWindows()

def save_frame_at_second(input_video, output_folder, second):
    # Open video
    cap = cv.VideoCapture(input_video)
    if not cap.isOpened():
        print(f"Error: Could not open video: {input_video}")
        return

    # Set video time to given second
    cap.set(cv.CAP_PROP_POS_MSEC, second * 1000)

    # Read one frame
    ret, frame = cap.read()
    
    # Save frame as image
    if ret:
        ensure_folder_exists(output_folder)

        image_path = os.path.join(output_folder, f"frame_{second}s.jpg")
        cv.imwrite(image_path, frame)
    
    cap.release()
    cv.destroyAllWindows()

