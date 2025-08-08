from work_space import loading_doc,spliting_doc,get_embeddings,vector_store,application_state
from pymongo import MongoClient
from langgraph.graph import START, StateGraph

from langchain_core.prompts import ChatPromptTemplate

import getpass
import os

if not os.environ.get("GOOGLE_API_KEY"):
  os.environ["GOOGLE_API_KEY"] = "enter your API key"

from langchain.chat_models import init_chat_model

llm = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
prompt = ChatPromptTemplate.from_template(
    "Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion:\n{question}"
)

MONGODB_CONNECTION_STRING = "enter your mongodb database"
MONGODB_DB_NAME = "RAGDB"
MONGODB_COLLECTION_NAME = "rag_collection"
ATLAS_VECTOR_SEARCH_INDEX_NAME = "default"  # name of vector index in Atlas
client = MongoClient(MONGODB_CONNECTION_STRING)
collection = client[MONGODB_DB_NAME][MONGODB_COLLECTION_NAME]

docs= loading_doc.loading_doc()

all_splits= spliting_doc.spliting_doc(docs)

embeddings=get_embeddings.get_embedding()

my_vector_store=vector_store.get_vector_store(embeddings,collection,ATLAS_VECTOR_SEARCH_INDEX_NAME)

response=my_vector_store.add_documents(all_splits)

State=application_state.State
def retrieve(state: State):
    retrieved_docs = my_vector_store.similarity_search(state["question"])
    return {"context": retrieved_docs}


def generate(state: State):
    docs_content = "\n\n".join(doc.page_content for doc in state["context"])
    messages = prompt.invoke({"question": state["question"], "context": docs_content})
    response = llm.invoke(messages)
    return {"answer": response.content}



graph_builder = StateGraph(State).add_sequence([retrieve, generate])
graph_builder.add_edge(START, "retrieve")
graph = graph_builder.compile()

q=input("enter qestion: ")
result = graph.invoke({"question": q})

print(f"Context: {result['context']}\n\n")
print(f"Answer: {result['answer']}")


