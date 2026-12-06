import whisper

class LocalTranscriber:

    def __init__(self):
        self.model = whisper.load_model("tiny")

    def transcribe(self, video_path):

        try:

            result = self.model.transcribe(
                video_path,
                fp16=False
            )

            return result["text"].strip()

        except Exception as error:

            print("Audio transcription error:", error)

            return ""
