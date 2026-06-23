import os
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()
import os

API_KEY = os.getenv("GEMINI_API_KEY")

# 1. THE CORE: This is the framework logic.
# 'PromptTemplate' comes from langchain_core. It doesn't know anything
# about Google or OpenAI; it just knows how to format strings.
template = "You are a helpful assistant for an Ethiopian shop. Suggest a use for: {item}"
prompt = PromptTemplate(input_variables=["item"], template=template)

# 2. THE INTEGRATION: This is the driver.
# 'ChatGoogleGenerativeAI' is the specific tool that knows how to speak
# to Gemini's servers.
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=API_KEY
)

# 3. THE "GLUE" (LCEL):
# The '|' symbol is a feature of the Core framework. It pipes the
# output of the prompt into the input of the model.
chain = prompt | llm

# 4. EXECUTION
response = chain.invoke({"item": "Teff"})
print(response.content)