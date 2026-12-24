from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
parser=StrOutputParser();
model = ChatOpenAI()
url = 'https://www.flipkart.com/apple-macbook-air-m2-16-gb-256-gb-ssd-macos-sequoia-mc7x4hn-a/p/itmdc5308fa78421'
loader=WebBaseLoader(url)
doc=loader.load();
prompt=PromptTemplate(
    template="Anaswer the following question \n{question} from the following text \n{text}"
    input_variables=['question','text']
)
chain=prompt|model|parser
result=chain.invoke({'question':"What is the product on which it was talking about?",'text':"doc[0].page_content"})
print(result);