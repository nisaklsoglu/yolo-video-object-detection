from video_utils import play_video, extract_frames, save_frame_at_second
from yolo_utils import run_yolo_on_image, run_yolo_on_video

INPUT_VIDEO = "/data/input_videos/IMG_9306.MOV"
INPUT_IMAGE = "/data/input_images/test.jpeg"
OUTPUT_FOLDER = "/data/output_videos"

MODEL_NAME = "yolov8n.pt"
DEVICE = "mps"


def main():
    # Sadece birini açıp dene

    # 1) Play video on the screen
    # play_video(INPUT_VIDEO)

    # 2) Extract all the frames from the video
    # extract_frames(INPUT_VIDEO, OUTPUT_FOLDER)

    # 3) Save frames on given second
    # save_frame_at_second(INPUT_VIDEO, OUTPUT_FOLDER, 5)

    # 4) Run YOLO on a single image
    # run_yolo_on_image(INPUT_IMAGE, OUTPUT_FOLDER, MODEL_NAME, DEVICE)

    # 5) Run YOLO on a video
    run_yolo_on_video(INPUT_VIDEO, OUTPUT_FOLDER, MODEL_NAME, DEVICE)


if __name__ == "__main__":
    main()