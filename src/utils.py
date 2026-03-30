import os
import cv2 as cv

def ensure_folder_exists(folder):
    if not os.path.exists(folder):
        print(f"Folder {folder} does not exist. Creating a folder")
        os.makedirs(folder)

def open_video_capture(video_path):
    cap = cv.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Error: Could not open video: {video_path}")
        return None
    
    return cap
