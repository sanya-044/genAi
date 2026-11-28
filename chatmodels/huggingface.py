from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1-0528",
    task="text-generation",
)

response =model= ChatHuggingFace(llm=llm)
model.invoke("who are you ?")
print(response.content)
