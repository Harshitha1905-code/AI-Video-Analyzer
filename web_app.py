import streamlit as st
import tempfile
import os

from app.pipeline import VideoAnalyzer

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Video Analyzer",
    page_icon="🎥",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

css = """
<style>

.stApp {
    background-color: #0b1120;
    color: #ffffff;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, label, span {
    color: #ffffff !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #111827 !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* MAIN PAGE UPLOAD BOX */

.main [data-testid="stFileUploader"] {
    background-color: #ffffff !important;
    border-radius: 12px;
    padding: 15px;
}

.main [data-testid="stFileUploader"] * {
    color: #000000 !important;
}

/* INPUT BOXES */

.main input {
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* SELECT BOXES */

.main [data-baseweb="select"] {
    background-color: #ffffff !important;
}

.main [data-baseweb="select"] * {
    color: #000000 !important;
}

/* BUTTONS */

.stButton > button {
    background-color: #4f46e5 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 25px !important;
    font-weight: bold !important;
}

.stButton > button:hover {
    background-color: #7c3aed !important;
    color: #ffffff !important;
}

/* DOWNLOAD BUTTON */

.stDownloadButton > button {
    background-color: #059669 !important;
    color: #ffffff !important;
    border-radius: 10px !important;
}

/* RESULT BOXES */

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff !important;
    border: 1px solid #334155;
    border-radius: 12px;
}

[data-testid="stVerticalBlockBorderWrapper"] * {
    color: #000000 !important;
}

/* PROGRESS BAR */

.stProgress > div > div > div > div {
    background-color: #16a34a !important;
}

/* ALERTS */

.stAlert {
    border-radius: 10px;
}

hr {
    border-color: #334155;
}

</style>
"""

st.markdown(css, unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🎥 Video Analyzer")

    st.write("AI-powered video understanding")

    st.markdown("---")

    st.subheader("Navigation")

    page = st.selectbox(
        "Choose a section",
        [
            "Home",
            "Video Analysis",
            "About Project"
        ]
    )

    st.markdown("---")

    st.subheader("Features")

    st.write("📹 Video Upload")
    st.write("🤖 AI Frame Analysis")
    st.write("📝 Video Summary")
    st.write("🎤 Audio Transcription")
    st.write("📥 Download Report")

    st.markdown("---")

    st.caption("Powered by Python, Ollama and Whisper")

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.title("AI Video Analyzer")

    st.markdown(
        """
        <p style="font-size:18px; color:#cbd5e1 !important;">
        Upload your video and let Artificial Intelligence
        analyze its visual content and audio.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("📹 Video Upload")
            st.write("Upload your video files easily.")

    with col2:
        with st.container(border=True):
            st.subheader("🤖 AI Analysis")
            st.write("Understand video frames using AI.")

    with col3:
        with st.container(border=True):
            st.subheader("🎤 Audio Analysis")
            st.write("Convert spoken words into text.")

    st.info("Select Video Analysis from the sidebar to get started.")

# --------------------------------------------------
# VIDEO ANALYSIS PAGE
# --------------------------------------------------

elif page == "Video Analysis":

    st.title("🎬 Video Analysis")

    st.write(
        "Upload a video to generate an AI-powered "
        "summary, frame descriptions and audio transcript."
    )

    st.markdown("---")

    uploaded_video = st.file_uploader(
        "Upload your video here",
        type=["mp4", "webm"],
        help="Supported formats: MP4 and WEBM"
    )

    if uploaded_video is not None:

        st.success("Video uploaded successfully!")

        st.subheader("Video Preview")

        st.video(uploaded_video)

        st.markdown("---")

        if st.button(
            "🚀 Analyze Video",
            use_container_width=True
        ):

            video_path = None

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=os.path.splitext(uploaded_video.name)[1]
                ) as temp_file:

                    temp_file.write(uploaded_video.getvalue())

                    video_path = temp_file.name

                st.markdown("---")

                st.subheader("Analysis Progress")

                progress_text = st.empty()

                progress_bar = st.progress(0)

                def show_progress(value, message):

                    progress_bar.progress(value)

                    progress_text.info(message)

                analyzer = VideoAnalyzer()

                result = analyzer.analyze(
                    video_path,
                    progress_callback=show_progress
                )

                progress_bar.progress(100)

                progress_text.success(
                    "Video analysis completed successfully!"
                )

                st.markdown("---")

                # VIDEO SUMMARY

                st.header("📌 Video Summary")

                with st.container(border=True):

                    st.write(result["summary"])

                st.markdown("---")

                # FRAME DESCRIPTIONS

                st.header("🎞️ Frame Descriptions")

                if result["frames"]:

                    for index, description in enumerate(
                        result["frames"],
                        start=1
                    ):

                        with st.container(border=True):

                            st.subheader(f"Frame {index}")

                            st.write(description)

                else:

                    st.warning("No important frames were detected.")

                st.markdown("---")

                # AUDIO TRANSCRIPT

                st.header("🎤 Audio Transcript")

                with st.container(border=True):

                    if result["transcript"]:

                        st.write(result["transcript"])

                    else:

                        st.info("No speech was detected in this video.")

                st.markdown("---")

                # DOWNLOAD REPORT

                st.header("📥 Download Report")

                report = (
                    "AI VIDEO ANALYSIS REPORT\n"
                    "========================\n\n"
                    + "VIDEO SUMMARY\n"
                    + "-------------\n"
                    + result["summary"]
                    + "\n\nFRAME DESCRIPTIONS\n"
                    + "------------------\n"
                )

                for index, description in enumerate(
                    result["frames"],
                    start=1
                ):

                    report += (
                        f"\nFrame {index}:\n"
                        f"{description}\n"
                    )

                report += (
                    "\n\nAUDIO TRANSCRIPT\n"
                    "----------------\n"
                    + result["transcript"]
                )

                st.download_button(
                    label="📥 Download Analysis Report",
                    data=report,
                    file_name="video_analysis_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )

            except ConnectionResetError:

                st.error(
                    "The connection to the AI service was interrupted."
                )

                st.warning(
                    "Please check whether Ollama is running "
                    "and try again."
                )

            except Exception as error:

                st.error(f"Analysis failed: {error}")

            finally:

                if video_path and os.path.exists(video_path):

                    os.remove(video_path)

# --------------------------------------------------
# ABOUT PROJECT PAGE
# --------------------------------------------------

elif page == "About Project":

    st.title("ℹ️ About AI Video Analyzer")

    st.write(
        """
        AI Video Analyzer is a Python-based project that
        analyzes uploaded videos using Artificial Intelligence.
        """
    )

    st.markdown("---")

    st.subheader("Technologies Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• OpenCV")
    st.write("• Ollama")
    st.write("• Moondream")
    st.write("• Whisper")

    st.markdown("---")

    st.subheader("Project Capabilities")

    st.write("1. Upload and preview videos.")
    st.write("2. Extract important frames.")
    st.write("3. Generate AI descriptions of frames.")
    st.write("4. Transcribe spoken audio into text.")
    st.write("5. Generate a complete analysis report.")