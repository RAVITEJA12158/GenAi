from langchain_community.document_loaders import TextLoader
T=TextLoader("C:/Users/tsnvr/OneDrive/Desktop/GenAi/GenAi/DocumentLoader/sample.txt")
doc=T.load()
print(doc)
print(doc[0].page_content)
print(doc[0].metadata)