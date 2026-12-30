from langchain_community.document_loaders import PyPDFLoader
loader=PyPDFLoader("C:/Users/tsnvr/OneDrive/Desktop/GenAi/GenAi/DocumentLoader/sample.pdf")
t=loader.load()
print(t)
print(t[0].page_content)
print(t[0].metadata)