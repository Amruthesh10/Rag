from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter


splitter=CharacterTextSplitter(
    separator="",
    chunk_size=10,
    chunk_overlap=1
)
data=TextLoader("document loaders/notes.txt")
docs=data.load()
chuncks=splitter.split_documents(docs)
for i in chuncks:
    print(i.page_content)
    print()
    print()
    print()