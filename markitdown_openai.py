from markitdown import MarkItDown
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
md = MarkItDown(llm_client=client, 
                llm_model="gpt-5-mini", 
                llm_prompt="Em 3 parágrafos descreva a imagem detalhadamente em pt-br")

result = md.convert("sandeco.jpg")

#salve o resultado em "processo_revisão.md"
with open("sandeco.md", "w", encoding="utf-8") as f:
    f.write(result.text_content)
    