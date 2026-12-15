from langchain_core.runnables import RunnableLambda

def count_token(text):
    return len(text.split())    

runnable = RunnableLambda(count_token)

result=runnable.invoke("My name is Ganesh")

print(result)