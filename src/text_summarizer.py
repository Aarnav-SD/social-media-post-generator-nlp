from langchain_ollama import OllamaLLM
from langchain.schema import StrOutputParser
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

def summarize_text(text):
    # Initialize the Ollama LLM
    summarization_llm = OllamaLLM(model="gemma3:4b", temperature=0.3)

    # Define the prompt template to tell the LLM what to do
    prompt_template_summarization = PromptTemplate(
        input_variables=["text"],
        template=(
            "Summarize the following text to then be used as context for generating a social media post:\n\n"
            "{text}\n\n"
            "Summary:"
        )
    )

    # Create the LLM chain
    summarization_chain = LLMChain(
        llm=summarization_llm,
        prompt=prompt_template_summarization,
        output_parser=StrOutputParser()  # Using StrOutputParser to get plain text output
    )

    # Generate the summary
    response = summarization_chain.invoke({
        "text": text,
    })
    
    # response is a dict with 'text' key
    final_response = response["text"].strip()

    return final_response