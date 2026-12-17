import uuid
from indexing import vectorstrore
from langchain.tools import tool
from deepagents.backends import StateBackend

backend = StateBackend()

@tool(parse_docstring=True)
def search_documentation(query:str) -> str:
    """
    search langchin Documentation and save matching chunks to the agent filesytem.

    Args: query: Natural Language search query.

    returns: File paths where retrieved chunks were saved under /retrieved/.

    """
    retrieved_doc = vectorstrore.similarity_search("query", k=4)
    batch_id = uuid.uuid4().hex[:8]
    uploads:list[tuple[str, bytes]] =[]
    saved_paths =list[str] =[]

    for index, doc in enumerate (retrieved_doc, start=1):
        path = f"/retrieved/{batch_id} chunks_{index}.md"
        content=(
            f"# Source: {doc.metadata.get('source', 'unknown')}\n\n"
            f"{doc.page_content}"
        )
        uploads.append((path, content.encode("utf-8")))
        saved_paths.append(path)
    
    backend.upload_files(uploads)
    return(
        f"saved {len(saved_paths)} documentation chunks:\n"
        + "\n".join(saved_paths)
    )
        
