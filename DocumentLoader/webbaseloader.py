from langchain_community.document_loaders import WebBaseLoader
url="https://www.geeksforgeeks.org/python-programming-language/"
loader=WebBaseLoader(url)
doc=loader.lazy_load()
for d in doc:
    print(d.page_content)
    print(d.metadata)
