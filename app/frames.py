import cv2
import numpy as np

class FrameExtractor:

    def __init__(self, max_frames=4):
        self.max_frames = max_frames

    def extract_frames(self, video_path):

        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            raise ValueError("Could not open video file")

        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        if fps <= 0 or total_frames <= 0:
            cap.release()
            raise ValueError("Invalid video file")

        duration = total_frames / fps

        if duration > 300:
            cap.release()
            raise ValueError("Maximum video duration is 5 minutes")

        positions = np.linspace(
            0,
            total_frames - 1,
            min(self.max_frames, total_frames),
            dtype=int
        )

        frames = []

        for position in positions:

            cap.set(cv2.CAP_PROP_POS_FRAMES, int(position))

            success, frame = cap.read()

            if success:
                height, width = frame.shape[:2]

                if width > 640:
                    new_height = int(height * 640 / width)

                    frame = cv2.resize(
                        frame,
                        (640, new_height)
                    )

                frames.append(frame)

        cap.release()

        return frames