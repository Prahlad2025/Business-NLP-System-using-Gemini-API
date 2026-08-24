import pandas as pd
from datetime import datetime
from pdf_reader import PDFReader
from config import GeminiConfig


class BusinessDocumentAnalyzer:
    """
    Professional business document analysis engine powered by Gemini API.
    
    Features:
    - Comprehensive business analysis
    - Financial, strategic, and operational evaluation
    - Action-item extraction
    - PDF → Text → Insights pipeline
    - Executive-level summarization
    """

    def __init__(self):
        """Initialize the Gemini model configuration."""
        self.config = GeminiConfig()
        self.model = self.config.get_generative_model()

    # ------------------------------------------------------------------
    # Core Document Analysis
    # ------------------------------------------------------------------
    def analyze_document(self, document_text: str, analysis_type: str = "comprehensive") -> str:
        """
        Generate a structured business analysis based on the selected type.
        Plain text output, no markdown symbols.

        Args:
            document_text (str): The business document content.
            analysis_type (str): One of ['comprehensive', 'financial', 'strategic', 'operational'].

        Returns:
            str: AI-generated analysis.
        """

        analysis_templates = {
            "comprehensive": {
                "focus": "overall business impact, executive insights, major decisions, and risks",
                "format": "Executive Summary, Key Findings, Risks, Recommendations, Next Steps"
            },
            "financial": {
                "focus": "revenue, expenses, margins, growth metrics, and financial risks",
                "format": "Financial Summary, Key Metrics, Trend Highlights, Budget Implications"
            },
            "strategic": {
                "focus": "market positioning, competition, long-term initiatives, and opportunities",
                "format": "Strategic Insights, Competitor Outlook, Key Opportunities, Strategic Actions"
            },
            "operational": {
                "focus": "execution efficiency, team performance, resourcing, and process bottlenecks",
                "format": "Operational Summary, Process Gaps, Efficiency Opportunities, Action Plan"
            }
        }

        template = analysis_templates.get(analysis_type, analysis_templates["comprehensive"])

        prompt = f"""
You are an experienced senior business analyst.

Analysis Focus: {template['focus']}

Document Content:
{document_text}

Provide a structured report using the following sections:
{template['format']}

Guidelines:
- Plain text only, no markdown or asterisks.
- Extract and highlight meaningful quantitative insights.
- Identify decisions, opportunities, risks, and implications.
- Keep the tone executive-ready, concise, and insightful.
- Provide actionable recommendations.
"""

        response = self.model.generate_content(prompt)
        return response.text

    # ------------------------------------------------------------------
    # Action Item Extraction
    # ------------------------------------------------------------------
    def extract_action_items(self, document_text: str) -> str:
        """
        Extract actionable tasks, owners, deadlines, and priorities.
        Plain text output.

        Args:
            document_text (str): Raw document content.

        Returns:
            str: Parsed action-item list.
        """

        prompt = f"""
Identify and extract actionable items from the following business document:

{document_text}

For each action, provide:
- Action Item
- Owner (if mentioned)
- Deadline (if mentioned)
- Priority (High / Medium / Low)

Format as a numbered plain-text list.
Do not use markdown symbols, bold, or asterisks.
If no explicit actions exist, state: "No specific action items identified."
"""

        response = self.model.generate_content(prompt)
        return response.text

    # ------------------------------------------------------------------
    # Executive Summary (5–6 bullet points)
    # ------------------------------------------------------------------
    def generate_simple_summary(self, document_text: str) -> str:
        """
        Produce a high-level executive summary limited to 5–6 essential insights.
        Plain text output.

        Args:
            document_text (str): Document text.

        Returns:
            str: Bullet-point summary.
        """

        prompt = f"""
Create an executive-ready summary of the following document.

Requirements:
- Only 5–6 concise bullet points.
- Focus on decisions, metrics, business impact, risks, and next steps.
- Plain text only, no markdown, asterisks, or special characters.
- Use professional, high-clarity language.
- Avoid long paragraphs.

Document:
{document_text}
"""

        response = self.model.generate_content(prompt)
        return response.text

    # ------------------------------------------------------------------
    # PDF Analysis Pipeline
    # ------------------------------------------------------------------
    def _read_pdf(self, filepath: str) -> str:
        """Internal helper to extract text from PDF safely."""
        try:
            text = PDFReader.read_pdf(filepath)
            if not text or len(text.strip()) < 20:
                return None
            return text
        except Exception as e:
            print(f"PDF read error: {e}")
            return None

    def analyze_pdf(self, filepath: str, analysis_type: str = "comprehensive") -> str:
        """Analyze a PDF directly."""
        pdf_text = self._read_pdf(filepath)
        if not pdf_text:
            return "Could not extract meaningful text from the PDF."
        return self.analyze_document(pdf_text, analysis_type)

    def extract_pdf_action_items(self, filepath: str) -> str:
        """Extract action items directly from a PDF."""
        pdf_text = self._read_pdf(filepath)
        if not pdf_text:
            return "Could not extract meaningful text from the PDF."
        return self.extract_action_items(pdf_text)

    def summarize_pdf(self, filepath: str) -> str:
        """Generate executive summary from a PDF."""
        pdf_text = self._read_pdf(filepath)
        if not pdf_text:
            return "Could not extract meaningful text from the PDF."
        return self.generate_simple_summary(pdf_text)
