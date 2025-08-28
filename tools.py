## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import SerperDevTool
from crewai.tools import tool
try:
    from crewai_tools import PDFSearchTool
except ImportError:
    PDFSearchTool = None
    
# Fallback PDF reading imports
try:
    import PyPDF2
except ImportError:
    try:
        import pypdf as PyPDF2
    except ImportError:
        PyPDF2 = None

import fitz  # PyMuPDF - more reliable for PDF extraction

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
class FinancialDocumentTool:
    @staticmethod
    @tool("Read PDF Document")
    def read_data_tool(path: str = 'data/sample.pdf') -> str:
        """Tool to read data from a PDF file from a given path

        Args:
            path (str, optional): Path of the PDF file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document content
        """
        try:
            # Check if file exists
            if not os.path.exists(path):
                return f"Error: File not found at path: {path}"
            
            full_report = ""
            
            # Try PyMuPDF first (most reliable)
            try:
                doc = fitz.open(path)
                for page_num in range(len(doc)):
                    page = doc.load_page(page_num)
                    text = page.get_text()
                    if text.strip():
                        full_report += text + "\n"
                doc.close()
                
                if full_report.strip():
                    # Clean up the text
                    full_report = full_report.replace('\n\n\n', '\n\n')
                    return full_report
            except Exception as e:
                print(f"PyMuPDF failed: {e}")
            
            # Fallback to PDFSearchTool if available
            if PDFSearchTool:
                try:
                    pdf_tool = PDFSearchTool(pdf=path)
                    content = pdf_tool.run("financial revenue profit loss assets liabilities cash flow")
                    if content and content.strip():
                        return content
                except Exception as e:
                    print(f"PDFSearchTool failed: {e}")
            
            # Final fallback to PyPDF2
            if PyPDF2:
                try:
                    with open(path, 'rb') as file:
                        reader = PyPDF2.PdfReader(file)
                        full_report = ""
                        
                        for page in reader.pages:
                            text = page.extract_text()
                            if text:
                                full_report += text + "\n"
                        
                        if full_report.strip():
                            return full_report
                        else:
                            return "Error: Could not extract text from PDF"
                            
                except Exception as e:
                    return f"Error reading PDF with PyPDF2: {str(e)}"
            
            return "Error: No PDF reading libraries available"
                
        except Exception as e:
            return f"Error processing file: {str(e)}"

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    @tool("Investment Analysis Tool")
    def analyze_investment_tool(financial_document_data: str) -> str:
        """Analyze financial document data for investment insights
        
        Args:
            financial_document_data (str): The financial document content to analyze
            
        Returns:
            str: Investment analysis results
        """
        if not financial_document_data or financial_document_data.strip() == "":
            return "Error: No financial document data provided for analysis"
            
        # Process and analyze the financial document data
        processed_data = financial_document_data.strip()
        
        # Clean up the data format
        processed_data = ' '.join(processed_data.split())  # Remove extra whitespaces
        
        # Basic analysis structure
        analysis_result = f"""
Investment Analysis Summary:
- Document Length: {len(processed_data)} characters
- Key Financial Terms Detected: {len([word for word in ['revenue', 'profit', 'loss', 'assets', 'liabilities'] if word.lower() in processed_data.lower()])}
- Analysis Status: Ready for detailed financial review

Processed Data Preview:
{processed_data[:500]}...
"""
        
        return analysis_result

## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    @tool("Risk Assessment Tool")
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """Create risk assessment based on financial document data
        
        Args:
            financial_document_data (str): The financial document content to assess
            
        Returns:
            str: Risk assessment results
        """
        if not financial_document_data or financial_document_data.strip() == "":
            return "Error: No financial document data provided for risk assessment"
            
        # Basic risk indicators
        risk_keywords = ['debt', 'liability', 'risk', 'loss', 'decline', 'decrease']
        positive_keywords = ['profit', 'growth', 'increase', 'revenue', 'assets']
        
        risk_score = sum(1 for keyword in risk_keywords if keyword.lower() in financial_document_data.lower())
        positive_score = sum(1 for keyword in positive_keywords if keyword.lower() in financial_document_data.lower())
        
        risk_assessment = f"""
Risk Assessment Summary:
- Risk Indicators Found: {risk_score}
- Positive Indicators Found: {positive_score}
- Overall Risk Level: {"High" if risk_score > positive_score else "Medium" if risk_score == positive_score else "Low"}
- Document Analysis: Complete

Risk Factors Identified:
{[keyword for keyword in risk_keywords if keyword.lower() in financial_document_data.lower()]}

Positive Factors Identified:
{[keyword for keyword in positive_keywords if keyword.lower() in financial_document_data.lower()]}
"""
        
        return risk_assessment