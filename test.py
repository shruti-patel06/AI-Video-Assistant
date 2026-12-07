from dotenv import load_dotenv

# Load API keys before importing modules that read them during initialization.
load_dotenv()
from utils.audio_processor import process_input
from core.transcriber import transcribe_all


# Pick a sample video and language; Hinglish input is routed through Sarvam.
# source = "https://www.youtube.com/watch?v=lOIiZD4iuto"

source = "https://www.youtube.com/watch?v=fr1f84rg4Nw"
language = "hinglish"

# Prepare audio chunks, then transcribe them in order.
chunks = process_input(source)
transcript = transcribe_all(chunks,language=language)

print("\n=====TRANSCRIPT=====\n")
print(transcript)