from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader

file=DirectoryLoader(
    path="/mnt/c/AgenticAI/Langchain/10.Documemnt_Loaders_26June/folder1",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

document=file.load()

print(len(document))

print(document[100].page_content)