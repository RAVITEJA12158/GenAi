from langchain_core.runnables import RunnableLambda
def word_count(text: str) -> int:
    return len(text.split())

word_count_runnable = RunnableLambda(word_count)
print(word_count_runnable.invoke("This is a test sentence to count the number of words."))  
# We can also use lamda fucntion inside the runnablelambda directly like this:
# RunnableLambda(Lambda text(variable):(what we wanan retun)len(text.split()))