from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from filereader import read_multiple_pdfs

load_dotenv()
embeddings= OpenAIEmbeddings(model="text-embedding-3-large")

vectorstrore= InMemoryVectorStore(embeddings)

DOC_PATH =[
    "/home/eddie/projects/ask_maxi_about_climate/pdfs/climate_change.pdf",
    "/home/eddie/projects/ask_maxi_about_climate/pdfs/global_warming.pdf"
]

docs =read_multiple_pdfs(DOC_PATH)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

all_splits = text_splitter.split_documents(docs)

print(f"splitted the Document into{len(all_splits)} chunks")

vectorstrore.add_documents(documents=all_splits)

print(f"indexed {len(all_splits)}chunks")