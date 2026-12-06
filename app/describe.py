class LocalDescriber:

    def describe(self, frame_descriptions, transcript=""):

        if not frame_descriptions:
            return "No important frames were detected."

        description = "VIDEO ANALYSIS SUMMARY\n"
        description += "======================\n"
        description += (
            f"The video contains {len(frame_descriptions)} "
            "important frames.\n"
        )

        description += "\nFRAME-BY-FRAME ANALYSIS:\n"

        for index, frame_description in enumerate(
            frame_descriptions, start=1
        ):
            description += (
                f"\nFrame {index}:\n"
                f"{frame_description}\n"
            )

        description += "\nOVERALL OBSERVATION:\n"
        description += (
            "The video frames were successfully extracted "
            "and analyzed using OpenCV. "
            "Brightness and visual details were examined.\n"
        )

        if transcript:
            description += (
                "\nAUDIO TRANSCRIPT:\n"
                f"{transcript}\n"
            )
        else:
            description += (
                "\nAUDIO TRANSCRIPT:\n"
                "Audio transcription is not enabled in Local Mode.\n"
            )

        return description
