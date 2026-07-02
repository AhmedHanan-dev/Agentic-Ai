import openai
from phi.agent import Agent
from phi.model.openai import OpenAIChat
import phi.api
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv
import os
import phi
from phi.playground import playground,serve_playground_app

load_dotenv()
openai.api_key = os.getenv('OPEN_API_KEY')
phi.app = os.getenv('PHI_API_KEY')

web_search_agent = Agent(
    name = 'Web search Agent',
    role = 'Search the web for information',
    model = OpenAIChat(''),
    tools=[DuckDuckGo()],
    show_tool_calls=True,
    markdown=True
)
finance_agent = Agent(
    name = 'Finance Ai Agent',
    model = OpenAIChat(''),
    tools = [YFinanceTools(
        stock_price=True,
        analyst_recommendations=True,
        company_info=True,
        company_news=True,
        key_financial_ratios=True
    )
    ],
    instructions=["use tables to display data"],
    show_tool_calls=True,
    markdown=True
)
app = playground(agent=[finance_agent,web_search_agent]).get_app()

if __name__ == '__main__':
    serve_playground_app('playground:app',reload=True)
