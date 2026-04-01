
# Seasonal Wardrobe Curator Agent

A Strands Agents SDK project that helps users curate their wardrobe for the current season using autonomous AI agent orchestration.

## Overview

This AI agent automatically detects the current season (accounting for Southern Hemisphere), researches recent fashion trends, calculates budget allocations in South African Rand (ZAR), and creates actionable shopping checklists with checkboxes.

## Features

- **Autonomous Tool Orchestration**: Agent decides which tools to use and when
- **Season Detection**: Automatically detects current season based on date and location (Southern Hemisphere support)
- **Fashion Trend Research**: Searches the web for recent fashion shows and trending styles
- **Budget Planning**: Calculates budget allocations across wardrobe categories using built-in calculator
- **Shopping Checklist Generation**: Creates organized checklists with checkboxes for tracking purchases
- **South African Localization**: Uses ZAR currency and realistic local pricing

## Tools

The agent uses four tools (3 custom + 1 built-in):

### Custom Tools
1. **Season Detector** (`season_detector.py`) - Determines current season based on date and location
2. **Web Search** (`web_search.py`) - Searches for fashion trends and runway shows
3. **File Operations** (`file_ops.py`) - Writes shopping checklists to files

### Built-in Tools
4. **Calculator** (from `strands-agents-tools`) - Performs budget calculations

## Project Structure

```
seasonal-wardrobe-curator/
├── src/
│   ├── agent.py              # Main agent implementation
│   ├── config.py             # Configuration (AWS region, model ID)
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── season_detector.py
│   │   ├── web_search.py
│   │   └── file_ops.py
│   └── models/
│       ├── __init__.py
│       └── bedrock_config.py
├── .env                      # Environment variables (not in repo)
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.8+
- AWS Account with Bedrock access
- AWS credentials configured
- Anthropic Claude Sonnet 4 model access in Amazon Bedrock

## Installation

1. Clone the repository:
```bash
git clone github.com/YOUR_USERNAME/seasonal-wardrobe-curator.git
cd seasonal-wardrobe-curator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:
```
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_access_key_here
AWS_SECRET_ACCESS_KEY=your_secret_key_here
```

## Requirements

```
strands-agents
strands-agents-tools
boto3
python-dotenv
ddgs
```

## Usage

Run the agent:
```bash
python src/agent.py
```

Example query:
```python
"I'm female. Help me curate my wardrobe for this season. My budget is R5000. 
Can you calculate how much I should allocate to different categories and 
create a shopping checklist?"
```

## How It Works

When you run the agent with a wardrobe curation request, it autonomously:

1. **Calls `get_current_season("South Africa")`** → Detects "Autumn 2026"
2. **Calls `web_search("Autumn 2026 fashion shows trends")`** → Finds current runway trends
3. **Calls `calculator`** → Allocates R5000 across categories (outerwear, tops, bottoms, accessories, footwear)
4. **Calls `write_file(...)`** → Saves the shopping checklist with checkboxes

The agent decides which tools to use, when, and in what order—no hardcoded orchestration logic required!

## Example Output

```
=== AUTUMN 2026 WARDROBE CHECKLIST ===

OUTERWEAR (Budget: R1800):
[ ] Oversized blazer - Neutral beige or camel tone
[ ] Leather jacket - Chocolate brown
[ ] Trench coat - Classic khaki

TOPS (Budget: R1200):
[ ] Silk blouse - Burgundy or deep green
[ ] Turtleneck sweater - Cream or charcoal grey
[ ] Knit cardigan - Rust orange

BOTTOMS (Budget: R1000):
[ ] Wide-leg trousers - Chocolate brown
[ ] Midi skirt - Pleated, rust orange
[ ] High-waisted jeans - Dark wash

ACCESSORIES (Budget: R600):
[ ] Leather handbag - Cognac brown
[ ] Silk scarf - Autumn floral print
[ ] Statement belt - Gold hardware

FOOTWEAR (Budget: R400):
[ ] Ankle boots - Suede, tan
[ ] Loafers - Leather, black
```

## Configuration

### Model Configuration

The agent uses Claude Sonnet 4 on Amazon Bedrock. To change models, update `src/config.py`:

```python
MODEL_ID = "us.anthropic.claude-sonnet-4-20250514-v1:0"
AWS_REGION = "us-east-1"
```

### System Prompt

Customize the agent's behavior by modifying the system prompt in `src/agent.py`.

## Key Concepts

### Autonomous Tool Orchestration

Unlike traditional automation where you write if-else logic for every scenario, this agent uses **autonomous orchestration**. You provide tools, and the agent reasons about which ones to use based on the user's request.

### Custom vs. Built-in Tools

- **Custom tools**: Built for domain-specific needs (season detection, specialized web search)
- **Built-in tools**: Community-maintained tools from `strands-agents-tools` (calculator, HTTP requests)

## Blog Post

This project is featured in my blog post: **"Understanding Tools in Agentic AI: A Beginner's Guide with Strands"**

[Link to blog post - coming soon]

## Future Enhancements (Part 2)

- **Model Context Protocol (MCP) Integration**: Connect to real fashion retail systems
- **Multi-Agent Architecture (A2A)**: Separate concerns into specialized agents (Trend Research Agent, Budget Planning Agent, Style Recommendation Agent)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Acknowledgments

- Built with strandsagents.com
- Powered by aws.amazon.com/bedrock
- Uses github.com/deedy5/duckduckgo_search

## Author

Veliswa - github.com/YOUR_USERNAME

## Related Resources

- strandsagents.com/docs
- docs.aws.amazon.com/bedrock
- github.com/strands-agents/tools
