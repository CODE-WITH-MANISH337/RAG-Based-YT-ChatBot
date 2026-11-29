# RAG-Based YouTube ChatBot

Ask questions about any YouTube video. The app fetches the video's transcript, stores it in a vector database, and answers your questions using only what was said in the video.

Built with **LangChain**, **Google Gemini**, and **FAISS**.

## Features

- Loads transcripts from YouTube videos (English and Hindi)
- Splits the transcript into overlapping chunks
- Embeds chunks with Gemini embeddings and stores them in FAISS
- Retrieves the most relevant chunks using MMR search
- Generates answers with Gemini, grounded in the transcript
- Says "I don't know" when the transcript doesn't contain the answer
- Modular code: each RAG stage lives in its own file

## How it works

```
OFFLINE (indexing)
  YouTube video ID → loader → chunker → embedding → indexer → FAISS store

ONLINE (question answering)
  question → retrieval → augmentation → generation → answer
```

| Stage | File | What it does |
|---|---|---|
| Loading | `src/indexing/loader.py` | Fetches the transcript for a video ID |
| Chunking | `src/indexing/chunker.py` | Splits text into chunks (size 1000, overlap 200) |
| Embedding | `src/indexing/embedding.py` | Converts chunks into vectors with Gemini |
| Indexing | `src/indexing/indexer.py` | Builds, saves, and loads the FAISS store |
| Retrieval | `src/Retrieval/retrieval.py` | Finds the top-k relevant chunks (MMR) |
| Augmentation | `src/Augmentation/augmentation.py` | Combines the chunks and question into a prompt |
| Generation | `src/Generation/generation.py` | Sends the prompt to Gemini and returns the answer |
| Pipeline | `main.py` | Connects all stages into one `RAGPipeline` class |
| Entry point | `run.py` | Runs the chatbot |

## Project structure

```
yt-chabot/
├── src/
│   ├── config.py
│   ├── indexing/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   ├── embedding.py
│   │   └── indexer.py
│   ├── Retrieval/
│   │   └── retrieval.py
│   ├── Augmentation/
│   │   └── augmentation.py
│   └── Generation/
│       └── generation.py
├── main.py          # RAGPipeline
├── run.py           # start here
├── requirements.txt
├── .env             # your API key (not uploaded to GitHub)
└── README.md
```

## Requirements

- Python 3.11 or 3.12 (recommended)
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

## Installation

1. Clone the repository:

```bash
git clone https://github.com/CODE-WITH-MANISH337/RAG-Based-YT-ChatBot.git
cd RAG-Based-YT-ChatBot
```

2. Create and activate a virtual environment:

```bash
python -m venv Langvenv

# Windows
Langvenv\Scripts\activate

# macOS / Linux
source Langvenv/bin/activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` yet:

```bash
pip install langchain langchain-core langchain-community langchain-google-genai langchain-text-splitters faiss-cpu youtube-transcript-api python-dotenv
```

4. Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your-api-key-here
```

## Usage

1. Open `run.py` and set the YouTube video ID. For `https://www.youtube.com/watch?v=abc123XYZ`, the ID is `abc123XYZ`.

2. Run the chatbot from the project root:

```bash
python run.py
```

3. Type your questions. Type `exit` to quit.

Example:

```
Ask a question (or type exit): What is this video about?
This video explains how RAG combines retrieval with a language model...
```

## Configuration

All settings are in `src/config.py`:

| Setting | Default | Meaning |
|---|---|---|
| `CHUNK_SIZE` | 1000 | Characters per chunk |
| `CHUNK_OVERLAP` | 200 | Characters shared between neighbouring chunks |
| `K` | 3 | Number of chunks retrieved per question |
| `Embedding_model` | `gemini-embedding-001` | Gemini embedding model |
| `Chat_model` | `gemini-2.5-flash` | Gemini chat model |

## Troubleshooting

| Problem | Fix |
|---|---|
| `404 NOT_FOUND` for the embedding model | Check the spelling: `gemini-embedding-001` (two d's) |
| `No module named 'faiss'` | Run `pip install faiss-cpu` |
| `No transcript available` | The video has no captions, or none in English or Hindi. Try another video |
| `ModuleNotFoundError: src` | Run the command from the project root folder |
| Authentication error | Check that `.env` contains a valid `GOOGLE_API_KEY` |

## Limitations

- Works only for videos that have a transcript
- Answers are limited to the retrieved chunks, so very broad questions may miss details
- No chat memory yet, so each question is answered on its own

## Future improvements

- Timestamps in answers, so users can jump to the exact moment in the video
- Chat memory for follow-up questions
- A Streamlit web interface
- Support for pasting a full YouTube URL
- Showing the source chunks with each answer

## Author

Manish ([CODE-WITH-MANISH337](https://github.com/CODE-WITH-MANISH337))
