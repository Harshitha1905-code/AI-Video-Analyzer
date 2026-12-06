import cv2
import ollama

class LocalVision:

    def analyze_frame(self, frame):

        success, image_data = cv2.imencode(
            ".jpg",
            frame,
            [cv2.IMWRITE_JPEG_QUALITY, 75]
        )

        if not success:
            return "Could not process this frame."

        response = ollama.chat(
            model="moondream",
            messages=[
                {
                    "role": "user",
                    "content": (
                        "Describe the important objects, "
                        "people, activities and surroundings "
                        "visible in this video frame. "
                        "Give a clear and accurate description."
                    ),
                    "images": [image_data.tobytes()]
                }
            ]
        )

        return response["message"]["content"]