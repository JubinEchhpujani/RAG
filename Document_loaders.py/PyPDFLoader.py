from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
parser=StrOutputParser();
model = ChatOpenAI()
loader=PyPDFLoader('dl_curriculum.pdf');
doc=loader.load();
print(doc[0])
print(doc[0].page_content);
