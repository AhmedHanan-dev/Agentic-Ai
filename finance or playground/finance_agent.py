import openai
from phi.model.groq import Groq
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
api_key = os.getenv('GROQ_API_KEY')

web_search_agent = Agent(
    name = 'Web search Agent',
    role = 'Search the web for information',
    model = Groq(id = ''),
    tools=[DuckDuckGo()],
    show_tool_calls=True,
    markdown=True
)
finance_agent = Agent(
    name = 'Finance Ai Agent',
    model = Groq(id = ''),
    tools = [YFinanceTools(
        stock_price=True,
        analyst_recommendations=True,
        company_info=True,
        company_news=True,
        key_financial_ratios=True,stock_fundamentals=True
    )
    ],
    instructions=["use tables to display data"],
    show_tool_calls=True,
    markdown=True
)
multi_ai_agent = Agent(
    model = Groq(id = ''),
    team = [web_search_agent,finance_agent],
    instructions=['always include source','use table to display the data'],
    show_tool_calls= True,
    markdown=True,
)
multi_ai_agent.print_response('summarize analyst recommendation and share the latest')