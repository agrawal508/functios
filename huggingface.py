from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    repo_id = "deepseek-ai/DeepSeek-V4-Flash"
)
model = ChatHuggingFace(llm = llm)
res = model.invoke("give me some important quesetions of tree, graph, array that can be ask in TCS aqt in 2026")
print(res.content)

