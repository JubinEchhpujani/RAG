from langchain.text_splitter import CharacterTextSplitter;
from langchain.community_document_loaders import PyPDFLoader
loader=PyPDFLoader("dl_curriculum.pdf")
docs=loader.load()
splitter=CharacterTextSplitter(
     chunk_size=200,
    chunk_overlap=0,
    separator=''
)
split=splitter.split_documents(docs);
print(split)