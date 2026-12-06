
import sys
from app.pipeline import VideoAnalyzer

def main():

    if len(sys.argv) < 2:
        print("Usage: python cli.py <video_path>")
        return

    video_path = sys.argv[1]

    analyzer = VideoAnalyzer()

    try:
        result = analyzer.analyze(video_path)

        print("\nVIDEO ANALYSIS RESULTS")
        print("----------------------")

        print("\nImportant Frame Descriptions:")

        for description in result["frames"]:
            print("-", description)

        print("\nFinal Video Summary:")
        print(result["summary"])

    except Exception as error:
        print("Error:", error)

if __name__ == "__main__":
    main()