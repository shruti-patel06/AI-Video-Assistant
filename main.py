
from dotenv import load_dotenv

load_dotenv()

from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarizer import summarize, generate_title
from core.extractor import (
    extract_action_items,
    extract_key_decisions,
    extract_questions
)
from core.rag_engine import build_rag_chain, ask_question


# --------------------------------------------------
# PIPELINE FUNCTION
# --------------------------------------------------

def run_pipeline(
    source: str,
    language: str = "English",
    progress_callback=None
) -> dict:

    print("\nStarting AI Video Assistant")
    print("=" * 60)

    # Progress update helper
    def update_progress(message: str, progress: float):

        print(f"[{int(progress * 100)}%] {message}")

        if progress_callback:
            progress_callback(message, progress)

    # --------------------------------------------------
    # 1. AUDIO PROCESSING
    # --------------------------------------------------

    update_progress(
        "Processing input and downloading audio...",
        0.10
    )

    chunks = process_input(source)

    if not chunks:
        raise ValueError("No audio chunks were generated from the input.")

    # --------------------------------------------------
    # 2. TRANSCRIPTION
    # --------------------------------------------------

    update_progress(
        "Transcribing audio using Whisper...",
        0.25
    )

    transcript = transcribe_all(
        chunks,
        language=language
    )

    if not transcript or not transcript.strip():
        raise ValueError("Transcription returned empty text.")

    print(
        f"\nRaw transcript (first 300 characters): "
        f"{transcript[:300]}"
    )

    # --------------------------------------------------
    # 3. TITLE GENERATION
    # --------------------------------------------------

    update_progress(
        "Generating video title...",
        0.40
    )

    title = generate_title(transcript)

    # --------------------------------------------------
    # 4. SUMMARIZATION
    # --------------------------------------------------

    update_progress(
        "Generating video summary...",
        0.52
    )

    summary = summarize(transcript)

    # --------------------------------------------------
    # 5. ACTION ITEM EXTRACTION
    # --------------------------------------------------

    update_progress(
        "Extracting action items...",
        0.65
    )

    action_items = extract_action_items(transcript)

    # --------------------------------------------------
    # 6. DECISION EXTRACTION
    # --------------------------------------------------

    update_progress(
        "Extracting key decisions...",
        0.75
    )

    decisions = extract_key_decisions(transcript)

    # --------------------------------------------------
    # 7. OPEN QUESTION EXTRACTION
    # --------------------------------------------------

    update_progress(
        "Identifying unresolved questions...",
        0.85
    )

    questions = extract_questions(transcript)

    # --------------------------------------------------
    # 8. VECTOR STORE + RAG
    # --------------------------------------------------

    update_progress(
        "Building vector database and initializing RAG...",
        0.95
    )

    rag_chain = build_rag_chain(transcript)

    # --------------------------------------------------
    # 9. PIPELINE COMPLETION
    # --------------------------------------------------

    update_progress(
        "Pipeline completed successfully!",
        1.0
    )

    print("\nAI Video Assistant pipeline completed.")
    print("=" * 60)

    return {
        "title": title,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_items,
        "key_decisions": decisions,
        "open_questions": questions,
        "rag_chain": rag_chain,
    }


# --------------------------------------------------
# CLI ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    source = input(
        "Enter YouTube URL or local file path: "
    ).strip()

    language = input(
        "Language (English/Hinglish): "
    ).strip() or "English"

    try:

        result = run_pipeline(
            source=source,
            language=language
        )

        print("\n" + "=" * 60)

        print(f"📌 Title: {result['title']}")

        print(f"\n📋 Summary:\n{result['summary']}")

        print(f"\n✅ Action Items:\n{result['action_items']}")

        print(f"\n🔑 Key Decisions:\n{result['key_decisions']}")

        print(f"\n❓ Open Questions:\n{result['open_questions']}")

        print("=" * 60)

        # ------------------------------------------
        # INTERACTIVE RAG CHAT
        # ------------------------------------------

        print(
            "\n💬 Chat with your video "
            "(type 'exit' to quit)\n"
        )

        rag_chain = result["rag_chain"]

        while True:

            question = input("You: ").strip()

            if question.lower() in ["exit", "quit", "q"]:
                print("👋 Goodbye!")
                break

            if not question:
                continue

            answer = ask_question(
                rag_chain,
                question
            )

            print(f"\n🤖 Assistant: {answer}\n")

    except Exception as e:

        print(f"\n❌ Pipeline Error: {e}")
