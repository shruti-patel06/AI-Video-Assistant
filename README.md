# AI Video Assistant

Turn a YouTube video or local audio/video file into a transcript, summary, action items, decisions, and open questions. You can also ask questions about the transcript.

## Setup

You need Python 3.13+, FFmpeg, Deno (for YouTube downloads), and a Groq API key.

1. Clone the repository and open its folder:

   ```powershell
   git clone https://github.com/shruti-patel06/AI-Video-Assistant.git
   cd AI-Video-Assistant
   ```

2. Create and activate a virtual environment, then install dependencies:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Copy the example environment file and add your API keys:

   ```powershell
   Copy-Item .env.exmaple .env
   ```

   Set `GROQ_API_KEY` in `.env`. For Hinglish transcription, also set `SARVAM_API_KEY`.

## Run

Start the web app:

```powershell
streamlit run app.py
```

Or use the command-line version:

```powershell
python main.py
```

Enter a YouTube URL or a local media file path and choose English or Hinglish. The first run may take longer while Whisper and the embedding model are downloaded.
