import cv2 as cv
import os
from ultralytics import YOLO
from utils import ensure_folder_exists

def run_yolo_on_image(image_path, output_folder, model_name, device):
    # Load the model
    model = YOLO(model_name)

    if not os.path.exists(image_path):
        print(f"Error: Image not found on the path: {image_path}")

    # Read the image
    frame = cv.imread(image_path)

    # Run model on the image
    results = model.predict(source=frame, device=device)
    result = results[0]

    # Draw the result
    annotated_frame = result.plot()

    # Show on the screen
    annotated_frame_resized = cv.resize(annotated_frame, (800, 600))
    cv.imshow("Result of YOLO algorithm", annotated_frame_resized)

    print("Press any key to close the window.")
    cv.waitKey(0)
    cv.destroyAllWindows()

    # Save
    ensure_folder_exists(output_folder)

    output_path = os.path.join(output_folder, "yolo_result.jpg")
    success = cv.imwrite(output_path, annotated_frame)

    if success:
        print(f"Image saved successfully: {os.path.abspath(output_path)}")
    else:
        print(f"Error: Image not saved")


def run_yolo_on_video(input_video, output_folder, model_name, device):
    # Load the model
    model = YOLO(model_name)

    # Open video
    cap = cv.VideoCapture(input_video)
    if not cap.isOpened():
        print(f"Error: Could not open video: {input_video}")
        return

    # Frame width and height
    frame_width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))

    # Output format
    ensure_folder_exists(output_folder)

    fourcc = cv.VideoWriter_fourcc(*"mp4v")
    out = cv.VideoWriter(os.path.join(output_folder, "output.mp4"), fourcc, 30.0, (frame_width, frame_height))

    while cap.isOpened():
        # Read frames in order
        ret, frame = cap.read()

        # If frame is read correctly ret is True
        if not ret:
            print("Can't recieve frame (stream end?). Exiting...")
            break

        # Run model on the image
        results = model.predict(source=frame, device=device)
        result = results[0]

        # Draw the result
        annotated_frame = result.plot()

        # Show it on the playing video
        cv.imshow("Live YOLO", annotated_frame)

        # Write it to output video
        out.write(annotated_frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv.destroyAllWindows()


