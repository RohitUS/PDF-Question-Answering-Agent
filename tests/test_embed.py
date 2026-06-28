from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

emb = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

result = emb.embed_query("Hello world")
print(len(result))
print(result[:5])