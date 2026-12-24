from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
parser=StrOutputParser();
model = ChatOpenAI()
loader=DirectoryLoader(
    path='Books',
    glob='*pdf',
    loader_cls='PyPDFLoader'
)

# docs=loader.load();
docs=loader.lazy_load();
for document in docs:
    print(document.page_content);
print(docs[326].page_content)
print(docs[326].metadata)
