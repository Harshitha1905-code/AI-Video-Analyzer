from app.frames import FrameExtractor
from app.vision import LocalVision
from app.transcribe import LocalTranscriber
from app.describe import LocalDescriber

class VideoAnalyzer:

    def __init__(self):

        self.extractor = FrameExtractor(max_frames=4)
        self.vision = LocalVision()
        self.transcriber = LocalTranscriber()
        self.describer = LocalDescriber()

    def analyze(self, video_path, progress_callback=None):

        def update_progress(value, message):

            if progress_callback:
                progress_callback(value, message)

        # STEP 1: Extract video frames

        update_progress(10, "Extracting video frames...")

        frames = self.extractor.extract_frames(video_path)

        update_progress(20, "Frame extraction completed.")

        # STEP 2: Analyze frames

        frame_descriptions = []

        total_frames = len(frames)

        for index, frame in enumerate(frames):

            update_progress(
                20 + int((index / total_frames) * 50),
                f"Analyzing frame {index + 1} of {total_frames}..."
            )

            result = self.vision.analyze_frame(frame)

            frame_descriptions.append(result)

            update_progress(
                20 + int(((index + 1) / total_frames) * 50),
                f"Completed frame {index + 1} of {total_frames}."
            )

        # STEP 3: Audio transcription

        update_progress(75, "Transcribing video audio...")

        transcript = self.transcriber.transcribe(video_path)

        update_progress(90, "Audio transcription completed.")

        # STEP 4: Generate summary

        update_progress(95, "Generating video summary...")

        summary = self.describer.describe(
            frame_descriptions,
            transcript
        )

        update_progress(100, "Analysis completed successfully!")

        return {
            "frames": frame_descriptions,
            "transcript": transcript,
            "summary": summary
        }