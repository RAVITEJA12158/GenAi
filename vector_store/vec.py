from langchain.vectorstores import chroma
vector_store=chroma(
    embedding_function=embedding,
    persist_directory="C:/Users/tsnvr/OneDrive/Desktop/GenAi/GenAi/vector_store/chroma"
    collection_name="my_collection"
)
vector_store.add_documents(t)
vector_store.delete(ids=["document_id_1", "document_id_2"])
vector_store.update(document_ids=["document_id_1"], document=[new_document])
vector_store.semantic_search(query="search query", k=5,filter={"metadata_field": "value"})
vector_store.semantic_search_with_scores(query="search query", k=5)
vector_store.get(include=[page_content, metadata], ids=["document_id_1", "document_id_2"
                                                        ])


