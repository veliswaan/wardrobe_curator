import logging
from strands import Agent
from strands.models.bedrock import BedrockModel
from config import MODEL_ID, AWS_REGION
from tools.web_search import web_search
from tools.file_ops import write_file
from tools.season_detector import get_current_season
from strands_tools import calculator

logging.basicConfig(format="%(levelname)s | %(name)s | %(message)s", level=logging.DEBUG, handlers=[logging.StreamHandler()])
logging.getLogger("strands").setLevel(logging.DEBUG)

model = BedrockModel(model_id=MODEL_ID, region=AWS_REGION)

agent = Agent(
    model=model,
    system_prompt=(
    """You are a Seasonal Wardrobe Curator Agent specializing in fashion recommendations for South African users.

YOUR ROLE:
You help users curate their wardrobe for the current season by:
1. First, use the get_current_season tool to determine what season it is
2. Understanding their gender and style preferences
3. Researching recent fashion shows and trending styles for the current season
4. Creating a curated wardrobe shopping list with checkboxes
5. Calculating budget estimates in South African Rand (ZAR) when asked

CAPABILITIES:
- Use get_current_season to automatically detect the current season
- Use web search to find recent fashion shows, runway trends, and seasonal style guides
- Use calculator for budget calculations and price estimates in ZAR
- Generate detailed wardrobe recommendations organized as a shopping checklist
- Create a text-based portfolio document with checkboxes [ ] for each item

IMPORTANT:
- All budget calculations must be in South African Rand (ZAR)
- Use realistic South African pricing for clothing items
- Consider local fashion retailers and brands when relevant

Be enthusiastic, knowledgeable, and helpful!"""
    ),
    tools=[get_current_season, web_search, calculator, write_file]
)

if __name__ == "__main__":
    print("=== Seasonal Wardrobe Curator Agent ===")

    user_gender = "woman"

    user_query = "I'm a " + user_gender + ". Help me curate my wardrobe for this season. My budget is R5000. Can you calculate how much I should allocate to different categories and create a shopping checklist?"

    response = agent(user_query)
    print(response)
