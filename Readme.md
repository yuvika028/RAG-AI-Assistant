
# RAG AI Teaching Assistant



A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about lecture videos and find relevant explanations with video numbers and timestamps.



  ## Features



  - Converts lecture videos into audio using FFmpeg.

  - Transcribes audio using OpenAI Whisper (large-v2).

  - Splits transcripts into smaller chunks with timestamps.

  - Generates embeddings using Ollama and BGE-M3.

  - Retrieves relevant content using cosine similarity.

  - Generates contextual answers using Ollama and Llama 3.2.

  - Restricts responses to course-related questions through prompt instructions.



  ## Tech Stack



  - Python

  - OpenAI Whisper

  - FFmpeg

  - Ollama

  - BGE-M3

  - Llama 3.2

  - Pandas, NumPy, Scikit-learn, Joblib



  ## Project Workflow



1  . Place lecture videos inside the `videos` folder.

2  . Run `video_to_mp3.py` to convert videos into audio.

3  . Run `mp3_to_jsons.py` to transcribe audio and generate timestamped JSON files.

4  . Run `merge_chunks.py` to combine transcript segments into larger chunks.

5  . Run `preprocessed_jsons.py` to generate embeddings and save them in `embeddings.joblib`.

6  . Run `process.incoming.py` to retrieve relevant content and generate answers.



  ## Prerequisites



  - Python installed.

  - FFmpeg installed and available in PATH.

  - Ollama installed and running.

  - Ollama models: `bge-m3` and `llama3.2`.



  ## Installation



Clone the repository:



```bash

git clone https://github.com/yuvika028/RAG-AI-Assistant.git

cd RAG-AI-Assistant

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Download the Ollama models:



```bash

ollama pull bge-m3

ollama pull llama3.2

```



Create the required folders:



```bash

mkdir videos audios jsons newjsons

```



  ## Run the Project



Run the scripts in this order:



```bash

python video  _to  _mp3.py

python mp3  _to  _jsons.py

python merge  _chunks.py

python preprocessed  _jsons.py

python process.incoming.py

```



Enter a course-related question in the terminal to get an answer with relevant video information and timestamps.



  ## Note



Video files, audio files, generated JSON files, and embedding files are local project data and are not included in the repository.

