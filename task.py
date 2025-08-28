## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, FinancialDocumentTool, InvestmentTool, RiskTool

## Creating a task to analyze financial documents
analyze_financial_document = Task(
    description="""Analyze the financial document thoroughly to answer the user's query: {query}
    
    Steps to follow:
    1. Read and extract data from the financial document using the PDF reader tool
    2. Identify key financial metrics, ratios, and performance indicators
    3. Analyze the company's financial health, profitability, and growth trends
    4. Assess market position and competitive advantages
    5. Provide evidence-based insights and recommendations
    6. Address the specific query asked by the user
    
    Focus on providing accurate, professional financial analysis based on the actual document content.""",

    expected_output="""Provide a comprehensive financial analysis report including:

    ## Executive Summary
    - Key findings and recommendations
    - Overall financial health assessment
    
    ## Financial Performance Analysis
    - Revenue and profitability trends
    - Key financial ratios and metrics
    - Year-over-year comparisons
    
    ## Risk Assessment
    - Identified risk factors
    - Market and operational risks
    - Financial stability indicators
    
    ## Investment Insights
    - Strengths and opportunities
    - Competitive positioning
    - Growth prospects
    
    ## Conclusions and Recommendations
    - Evidence-based investment recommendations
    - Risk considerations
    - Strategic outlook
    
    Ensure all analysis is based on actual data from the financial document and provide specific examples and numbers where available.""",

    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool, search_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="""Conduct detailed investment analysis based on the financial document data.
    
    User query: {query}
    
    Analyze:
    1. Investment attractiveness of the company
    2. Financial performance metrics and trends
    3. Valuation indicators and market position
    4. Growth potential and future prospects
    5. Dividend policy and shareholder returns
    6. Competitive advantages and market share
    
    Provide professional investment recommendations based on thorough financial analysis.""",

    expected_output="""Investment Analysis Report:

    ## Investment Thesis
    - Clear investment recommendation (Buy/Hold/Sell)
    - Supporting rationale based on financial data
    
    ## Key Investment Metrics
    - P/E ratio, ROE, ROA, and other relevant ratios
    - Revenue and earnings growth rates
    - Debt levels and financial leverage
    
    ## Competitive Analysis
    - Market position and competitive advantages
    - Industry comparison where relevant
    
    ## Risk-Reward Assessment
    - Potential upside and downside scenarios
    - Key risk factors for investors
    
    ## Investment Recommendations
    - Target price or valuation range
    - Time horizon for investment
    - Portfolio allocation suggestions
    
    All recommendations must be based on factual financial data from the document.""",

    agent=investment_advisor,
    tools=[FinancialDocumentTool.read_data_tool, InvestmentTool.analyze_investment_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="""Perform comprehensive risk analysis of the company based on financial document data.
    
    User query: {query}
    
    Assess:
    1. Financial risks (liquidity, credit, market risks)
    2. Operational risks and business model sustainability
    3. Industry and market risks
    4. Regulatory and compliance risks
    5. ESG (Environmental, Social, Governance) factors
    6. Risk mitigation strategies
    
    Provide balanced and realistic risk assessment based on quantitative data.""",

    expected_output="""Risk Assessment Report:

    ## Executive Risk Summary
    - Overall risk rating (Low/Medium/High)
    - Top 3 risk factors identified
    
    ## Financial Risk Analysis
    - Liquidity ratios and cash flow analysis
    - Debt levels and coverage ratios
    - Credit risk indicators
    
    ## Operational Risk Factors
    - Business model risks
    - Market dependency and concentration
    - Operational efficiency metrics
    
    ## Market and Industry Risks
    - Industry cyclicality and trends
    - Competitive threats
    - Regulatory environment
    
    ## Risk Mitigation Recommendations
    - Suggested risk management strategies
    - Monitoring indicators
    - Contingency planning suggestions
    
    Base all risk assessments on actual financial data and provide specific metrics where available.""",

    agent=risk_assessor,
    tools=[FinancialDocumentTool.read_data_tool, RiskTool.create_risk_assessment_tool],
    async_execution=False,
)

## Creating a document verification task    
verification = Task(
    description="""Verify and validate the financial document to ensure it contains relevant financial information.
    
    Check:
    1. Document type and format validation
    2. Presence of key financial statements
    3. Data completeness and consistency
    4. Document authenticity indicators
    5. Relevant financial metrics availability
    
    Provide assessment of document quality and usability for financial analysis.""",

    expected_output="""Document Verification Report:

    ## Document Validation Summary
    - Document type: [Financial Report/Annual Report/Quarterly Filing/Other]
    - Validation status: [Verified/Partial/Issues Found]
    
    ## Content Assessment
    - Financial statements present: [Income Statement/Balance Sheet/Cash Flow]
    - Key metrics availability: [Revenue/Profit/Assets/Liabilities]
    - Data quality: [Complete/Partial/Incomplete]
    
    ## Recommendations
    - Document suitability for analysis
    - Any data gaps or limitations identified
    - Suggested additional information needed
    
    ## File Information
    - File path and processing status
    - Document length and structure
    - Any technical issues encountered
    
    Provide clear assessment of whether the document is suitable for financial analysis.""",

    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)