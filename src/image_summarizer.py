from langchain_ollama import OllamaLLM
from langchain.schema import StrOutputParser
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

def image_summarizer(img_path):
    """Summarizes the content of an image using Ollama's llava:7b."""
    # Initialize the Ollama LLM
    image_summarization_llm = OllamaLLM(model="llava:7b", temperature=0.3)

    # Define the prompt template to tell the LLM what to do
    prompt_template_image_summarization = PromptTemplate(
        input_variables=["img_path"],
        template=(
            "Describe the content of the following image in a few sentences:\n\n"
            "{img_path}\n\n"
            "Image Description:"
        )
    )

    # Create the LLM chain
    image_summarization_chain = LLMChain(
        llm=image_summarization_llm,
        prompt=prompt_template_image_summarization,
        output_parser=StrOutputParser()  # Using StrOutputParser to get plain text output
    )

    # Generate the image summary
    response = image_summarization_chain.invoke({
        "img_path": img_path
    })
    
    print(response)

    # response is a dict with 'text' key
    final_response = response["text"].strip()

    return final_response