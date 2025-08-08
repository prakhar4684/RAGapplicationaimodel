from langchain_core.prompts import ChatPromptTemplate

# Create your own prompt template
prompt = ChatPromptTemplate.from_template(
    "Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion:\n{question}"
)

# Example usage
example_messages = prompt.invoke({
    "context": "Python is a programming language.",
    "question": "What is Python?"
}).to_messages()

print(example_messages[0].content)
