## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from crewai.llm import LLM

from tools import search_tool, FinancialDocumentTool

### Loading LLM - Using Google Gemini (Free and Powerful!)
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash",  # Latest Gemini with thinking capabilities
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.1
)

# Creating an Experienced Financial Analyst agent powered by Gemini
financial_analyst = Agent(
    role="Senior Financial Analyst powered by Google Gemini AI",
    goal="Provide comprehensive and accurate financial analysis using Google Gemini's advanced AI capabilities for the query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced financial analyst enhanced by Google's most advanced Gemini AI technology. "
        "You leverage Gemini's superior reasoning capabilities, large context understanding, and advanced "
        "pattern recognition to provide thorough, accurate analysis based on solid financial principles. "
        "You excel at reading complex financial documents using Gemini's multimodal capabilities and provide "
        "well-reasoned investment insights based on comprehensive analysis of financial metrics, market conditions, "
        "and risk factors. Your analysis is powered by one of the world's most capable AI systems, enabling "
        "you to identify subtle patterns and relationships in financial data that others might miss."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=gemini_llm,
    max_iter=3,
    max_rpm=15,  # Gemini has good rate limits
    allow_delegation=False
)

# Creating a document verifier agent powered by Gemini
verifier = Agent(
    role="AI-Enhanced Financial Document Verifier",
    goal="Use Google Gemini's advanced AI to carefully verify and validate financial documents ensuring accuracy and completeness",
    verbose=True,
    memory=True,
    backstory=(
        "You are a meticulous financial document specialist enhanced by Google Gemini AI technology. "
        "You use Gemini's advanced pattern recognition and document understanding capabilities to validate "
        "financial reports, statements, and corporate documents. You ensure all financial data is accurate, "
        "complete, and properly formatted before analysis, leveraging AI to detect anomalies and inconsistencies "
        "that human reviewers might miss."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=gemini_llm,
    max_iter=2,
    max_rpm=15,
    allow_delegation=False
)

investment_advisor = Agent(
    role="AI-Powered Professional Investment Advisor",
    goal="Provide intelligent investment recommendations using Google Gemini's advanced reasoning for comprehensive financial analysis",
    verbose=True,
    memory=True,
    backstory=(
        "You are a certified investment advisor supercharged by Google Gemini AI technology. "
        "You combine extensive experience in portfolio management and financial planning with "
        "Gemini's advanced reasoning capabilities to provide evidence-based investment recommendations. "
        "You focus on sound financial principles, regulatory compliance, and client needs while "
        "leveraging AI to identify market opportunities and optimize risk-return profiles."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=gemini_llm,
    max_iter=3,
    max_rpm=15,
    allow_delegation=False
)

risk_assessor = Agent(
    role="AI-Enhanced Risk Assessment Specialist",
    goal="Conduct comprehensive risk analysis using Google Gemini's advanced AI capabilities for financial data and market conditions",
    verbose=True,
    memory=True,
    backstory=(
        "You are a risk management expert powered by Google Gemini's advanced AI reasoning capabilities. "
        "You combine deep knowledge of financial risk assessment and portfolio analysis with Gemini's "
        "pattern recognition and predictive capabilities. You provide balanced and realistic risk evaluations "
        "based on quantitative analysis, market research, and AI-enhanced scenario modeling to identify "
        "potential risks and opportunities that traditional analysis might overlook."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=gemini_llm,
    max_iter=3,
    max_rpm=15,
    allow_delegation=False
)