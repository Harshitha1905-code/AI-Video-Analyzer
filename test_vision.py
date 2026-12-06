import cv2
import ollama
import time

video_path = "samples/sample.mp4"

cap = cv2.VideoCapture(video_path)

success, frame = cap.read()
cap.release()

if not success:
    print("Could not read video.")
else:
    success, image = cv2.imencode(".jpg", frame)

    print("Testing Qwen vision model...")

    start = time.time()

    response = ollama.chat(
        model="moondream",
        messages=[
            {
                "role": "user",
                "content": "Describe this image in two sentences.",
                "images": [image.tobytes()]
            }
        ]
    )

    print(response["message"]["content"])

    print("Time taken:", round(time.time() - start, 2), "seconds")
    