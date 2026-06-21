from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from app.utils.video_id import get_video_id
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_community.vectorstores import FAISS
import os
import shutil
load_dotenv()


EMBEDDINGS = OpenAIEmbeddings()

def ingest_document(url):
    video_id = get_video_id(url)

    transcript = YouTubeTranscriptApi().fetch(video_id)
    full_text = "\n".join(snippet.text for snippet in transcript)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20
    )
    docs = splitter.create_documents([full_text],metadatas=[{
        "source": url,
        "video_id": video_id
    }])
    # Remove old vector store if it exists
    if os.path.exists("vector_store"):
        shutil.rmtree("vector_store")

    vectorstore = FAISS.from_documents(
        docs,
        EMBEDDINGS
    )

    vectorstore.save_local("vector_store")


def retrive(query,k=5):
    db = FAISS.load_local("vector_store",EMBEDDINGS,allow_dangerous_deserialization=True)
    docs = db.similarity_search(query,k=k)
    return docs
