from langchain_core.prompts import PromptTemplate


resume_prompt = PromptTemplate(
    input_variables=["question", "context"],
    template="""
    You are an intelligent CV Analyzer.

    Context:
    {context}

    User Question:
    {question}

    Give accurate response.
    """
)