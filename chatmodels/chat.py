from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

#os.environ["GOOGLE_API_KEY"] = "..."

model = init_chat_model(model="google_genai:gemini-3.8-flash", temperature=0)
response=model.invoke("what is cricket")
print (response.content)
