from langchain.text_splitter import SemantiChunker;
from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
Splitter=SemantiChunker(
    OpenAIEmbeddings,breakpoint_threshold_type="standard deviation",
    breakpoint_threshold_amount=1
)
sample = """
Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass. The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.


Terrorism is a big danger to peace and safety. It causes harm to people and creates fear in cities and villages. When such attacks happen, they leave behind pain and sadness. To fight terrorism, we need strong laws, alert security forces, and support from people who care about peace and safety.
"""




result=Splitter.create_documents([sample]);
# can use split_text and split_documents also
print(result)
