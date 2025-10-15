from langchain_ollama import OllamaLLM
from langchain.schema import StrOutputParser
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from src.image_summarizer import image_summarizer
from src.text_summarizer import summarize_text
from src.scraper import scraper

def generate_post(user_input, platform, input_type):
    # Map platform to tone/style
    input_platform_map = {
        "LinkedIn": "a professional and formal tone suitable for LinkedIn",
        "Twitter": "a concise and engaging tone suitable for Twitter",
        "Instagram": "a casual and visually appealing tone suitable for Instagram"
    }

    style = input_platform_map.get(platform, "a neutral tone")

    # Initialize the Ollama LLM
    post_generator_llm = OllamaLLM(model="gemma3:4b", temperature=0.7)

    # Define the prompt template to tell the LLM what to do
    prompt_template_post_generator = PromptTemplate(
        input_variables=["input", "platform", "style"],
        template=(
            "Generate a social media post on {input} for the platform '{platform}' with the following style: {style} pretend as if the post you've generated is the final post that will be exactly copy pasted on the platform.\n\n"
            "{input}\n\n"
            "Social Media Post:"
        )
    )

    # Create the LLM chain
    post_generator_chain = LLMChain(
        llm=post_generator_llm,
        prompt=prompt_template_post_generator,
        output_parser=StrOutputParser()  # Using StrOutputParser to get plain text output
    )

    # generate based on input type
    if input_type == "Image":
        llm_input = image_summarizer(user_input)
    elif input_type == "Link":
        llm_input = scraper(user_input)
    elif input_type == "Text":
        llm_input = summarize_text(user_input)
    else:
        llm_input = user_input  # Fallback to raw input if type is unknown

    # Prepare the input for the LLM
    llm_input = f"Content: {llm_input}"

    # Generate the social media post
    response = post_generator_chain.invoke({
        "input": llm_input,
        "platform": platform,
        "style": style
    })

    # response is a dict with 'text' key
    final_response = response["text"].strip()

    return final_response