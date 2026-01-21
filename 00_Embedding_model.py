from langchain_huggingface import HuggingFaceEndpointEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

# os.environ["HUGGINGFACEHUB_API_TOKEN"] = "your_token_here"

embeddings = HuggingFaceEndpointEmbeddings(
    repo_id="sentence-transformers/all-mpnet-base-v2",
    task="feature-extraction"
)

vector = embeddings.embed_query("This is a cloud-based embedding.")
print(vector)