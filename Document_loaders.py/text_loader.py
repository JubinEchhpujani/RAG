from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
parser=StrOutputParser();
model = ChatOpenAI()
loader=TextLoader('Cricket.txt',encoding='utf-8')
doc=loader.load()
print(type(doc))
print(type(doc[0]))
print(doc[0]);
print(len(doc))
prompt=PromptTemplate(
    template="Write a summary on the poem {poem}"
    input_variables=['poem']
)
chain=prompt|model|parser
result=chain.invoke({'poem':doc[0].page_content});
print(result);