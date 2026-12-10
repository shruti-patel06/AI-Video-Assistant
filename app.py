
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from main import run_pipeline, ask_question

# --------------------------------------------------
# CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎙️",
    layout="wide"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "result" not in st.session_state:
    st.session_state.result = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processing_error" not in st.session_state:
    st.session_state.processing_error = None


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        max-width: 1100px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    .hero {
        text-align: center;
        padding: 35px 0 20px 0;
    }

    .hero h1 {
        font-size: 2.8rem;
        font-weight: 750;
        letter-spacing: -1.5px;
    }

    .hero p {
        color: #888888;
        font-size: 1.05rem;
    }

    .step-card {
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 12px;
        padding: 20px;
        min-height: 145px;
    }

    .step-card h4 {
        margin-bottom: 8px;
    }

    div[data-testid="stForm"] {
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 14px;
        padding: 24px;
    }

    .muted {
        color: #888888;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🎙️ AI Video Assistant</h1>
    <p>
        Turn long videos into meaningful insights.<br>
        Summaries, action items, decisions and intelligent conversations.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CENTERED INPUT SECTION
# --------------------------------------------------

if st.session_state.result is None:

    left, center, right = st.columns([1, 5, 1])

    with center:

        st.write("")

        with st.form("video_input_form"):

            st.markdown("### Start with a video")
            st.caption(
                "Paste a YouTube link or enter the path to a local audio/video file."
            )

            source = st.text_input(
                "Video URL or file path",
                placeholder="https://youtube.com/watch?v=...",
                label_visibility="collapsed"
            )

            language = st.selectbox(
                "Transcription language",
                ["English", "Hinglish"]
            )

            submitted = st.form_submit_button(
                "✨  Analyze Video",
                use_container_width=True,
                type="primary"
            )

        if submitted:

            if not source.strip():
                st.warning("Please enter a video URL or file path.")

            else:
                st.session_state.messages = []
                st.session_state.processing_error = None

                progress_bar = st.progress(0)

                status = st.status(
                    "Initializing your AI pipeline...",
                    expanded=True
                )

                def progress_callback(message, progress):
                    progress_bar.progress(progress)
                    status.write(f"⚙️ {message}")

                try:
                    result = run_pipeline(
                        source=source.strip(),
                        language=language,
                        progress_callback=progress_callback
                    )

                    st.session_state.result = result

                    status.update(
                        label="Analysis completed successfully!",
                        state="complete",
                        expanded=False
                    )

                    st.rerun()

                except Exception as e:
                    st.session_state.processing_error = str(e)

                    status.update(
                        label="Something went wrong",
                        state="error",
                        expanded=True
                    )

                    st.error(f"Error: {e}")

    # --------------------------------------------------
    # HOW IT WORKS
    # --------------------------------------------------

    st.write("")
    st.write("")
    st.divider()

    st.markdown(
        "<h3 style='text-align:center'>How it works</h3>",
        unsafe_allow_html=True
    )

    st.write("")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="step-card">
            <h4>🎧 01. Transcribe</h4>
            <p class="muted">
                Extract audio and convert speech into text using Whisper.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="step-card">
            <h4>🧠 02. Analyze</h4>
            <p class="muted">
                Generate summaries, action items, decisions and open questions.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="step-card">
            <h4>💬 03. Ask Anything</h4>
            <p class="muted">
                Search the transcript and ask questions using Retrieval-Augmented Generation.
            </p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# RESULTS DASHBOARD
# --------------------------------------------------

else:

    result = st.session_state.result

    st.success("Video analysis completed")

    st.title(result["title"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Transcription", "Complete")
    col2.metric("Summary", "Generated")
    col3.metric("Analysis", "Complete")
    col4.metric("RAG Assistant", "Ready")

    st.divider()

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Summary",
        "✅ Action Items",
        "🔑 Decisions",
        "❓ Open Questions",
        "📄 Transcript"
    ])

    with tab1:
        st.subheader("Video Summary")
        st.markdown(result["summary"])

    with tab2:
        st.subheader("Action Items")
        st.markdown(result["action_items"])

    with tab3:
        st.subheader("Key Decisions")
        st.markdown(result["key_decisions"])

    with tab4:
        st.subheader("Open Questions")
        st.markdown(result["open_questions"])

    with tab5:
        st.subheader("Full Transcript")
        st.text_area(
            "Transcript",
            result["transcript"],
            height=400
        )

    # --------------------------------------------------
    # RAG CHAT
    # --------------------------------------------------

    st.divider()

    st.header("💬 Chat with your video")

    st.caption(
        "Ask questions about the video. Answers are generated using the transcript."
    )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask a question about your video...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching the transcript..."):

                try:
                    answer = ask_question(
                        result["rag_chain"],
                        question
                    )

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Unable to generate answer: {e}")

    st.divider()

    if st.button("← Analyze another video"):
        st.session_state.result = None
        st.session_state.messages = []
        st.session_state.processing_error = None
        st.rerun()
