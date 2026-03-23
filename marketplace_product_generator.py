from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from prompt_template import system_template_text, user_template_text
from marketplace_product_model import MarketPlaceProductModel

def generate_marketplace_product(product, openai_api_key):

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template_text),
        ("user", user_template_text)
    ])

    model = ChatOpenAI(model="gpt-4o-mini", api_key=openai_api_key)
    output_parser = PydanticOutputParser(pydantic_object=MarketPlaceProductModel)

    chain = prompt | model | output_parser

    result = chain.invoke({
        "product_title": product,
        "parser_instructions": output_parser.get_format_instructions()
    })

    return result
