from langchain_unstructured import UnstructuredLoader

file_paths = [
    "Resources/nexatech_company_profile.pdf"
]


loader = UnstructuredLoader(file_paths)
docs=loader.load()
print(len(docs))
print(docs[0].page_content)
print(docs[1].metadata)