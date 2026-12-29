from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
template=PromptTemplate(
    template="""
 Generate a joke on this topic: {topic}
""",
input_variables=["topic"]
)
chat=ChatOpenAI(model='gpt-4o-mini')
parser=StrOutputParser()
chain=RunnableSequence(template, chat, parser)
print(chain.invoke({"topic":"AI"}))