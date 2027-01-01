from langchain_community.document_loaders import TextLoader, DirectoryLoader

file=DirectoryLoader(
    path="/mnt/c/AgenticAI/Langchain/10.Documemnt_Loaders_26June/folder1",
    glob="*.txt",
    loader_cls=TextLoader
)

document=file.load()

print(len(document))

print(document[0].metadata)