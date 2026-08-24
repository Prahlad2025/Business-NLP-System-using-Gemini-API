import pandas as pd
import time
import re
import json
from collections import Counter
from config import GeminiConfig

class CustomerSentimentAnalyzer:
    """
    Customer Sentiment Analyzer using Gemini/GPT models.
    
    Features:
    - Analyze individual or batch customer feedback
    - Calculate overall sentiment metrics
    - Throttle API calls to respect quotas
    """

    def __init__(self):
        # Initialize Gemini configuration
        self.config = GeminiConfig()
        # Use GPT-5-mini model (ensure your config supports model selection internally)
        self.model = self.config.get_generative_model()  

    def clean_and_parse_json(self, text: str) -> dict:
        """
        Clean extra characters from API response and parse JSON.
        Returns dict with at least 'overall_sentiment' and 'urgency_level'.
        """
        cleaned = re.sub(r'```.*?```', '', text, flags=re.DOTALL).strip()
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            return {"overall_sentiment": "unknown", "urgency_level": "N/A", "raw_output": cleaned}

    def analyze_sentiment(self, feedback_text: str) -> dict:
        """
        Analyze sentiment of a single customer feedback.
        Returns a dictionary with overall_sentiment and urgency_level.
        """
        prompt = f"""
Analyze the sentiment of the following customer feedback with business context:

Customer Feedback: "{feedback_text}"

Return a JSON object with:
- overall_sentiment: positive/negative/neutral
- confidence_score: 0.0-1.0
- emotional_tone: specific emotion
- urgency_level: low/medium/high
- business_impact: brief description
"""
        response = self.model.generate_content(prompt)
        return self.clean_and_parse_json(response.text)

    def analyze_csv_from_github(
        self, github_csv_url: str, feedback_column: str = "review",
        sample_size: int = 20, batch_size: int = 1, delay_sec: int = 15
    ):
        """
        Download CSV from GitHub, analyze customer feedback, and print sentiment metrics.
        """
        print(f"Downloading CSV from GitHub: {github_csv_url}")
        df = pd.read_csv(github_csv_url)

        if feedback_column not in df.columns:
            print(f"❌ Column '{feedback_column}' not found in CSV.")
            return

        # Sample feedback for testing
        df_sample = df.sample(n=sample_size, random_state=42) if sample_size and len(df) > sample_size else df.copy()

        results = []
        total_reviews = len(df_sample)
        print(f"Analyzing {total_reviews} feedback items...")

        for i, feedback in enumerate(df_sample[feedback_column].dropna(), 1):
            print(f"Processing feedback {i}/{total_reviews}...", end="\r")
            analysis = self.analyze_sentiment(feedback)
            results.append(analysis)

            if i % batch_size == 0:
                time.sleep(delay_sec)  # throttle API calls

        print("\n✅ Analysis complete.\n")

        # Calculate metrics
        sentiments = [r.get("overall_sentiment", "unknown") for r in results]
        urgencies = [r.get("urgency_level", "N/A") for r in results]

        pos_count = sentiments.count("positive")
        neg_count = sentiments.count("negative")
        neu_count = sentiments.count("neutral")
        most_common_urgency = Counter(urgencies).most_common(1)[0][0] if urgencies else "N/A"

        # Print metrics
        print("=== CUSTOMER SENTIMENT METRICS ===")
        print(f"Total Feedback Analyzed: {len(results)}")
        print(f"Positive: {pos_count}")
        print(f"Negative: {neg_count}")
        print(f"Neutral: {neu_count}")
        print(f"Most Common Urgency Level: {most_common_urgency}")


# ---------------------- TEST ----------------------
if __name__ == "__main__":
    analyzer = CustomerSentimentAnalyzer()

    github_csv_url = "https://raw.githubusercontent.com/Infinitode/CRSD/main/data.csv"

    analyzer.analyze_csv_from_github(
        github_csv_url=github_csv_url,
        feedback_column="review",  # Column in CSV
        sample_size=10,            # Number of feedback items to test
        batch_size=1,              # API calls per batch
        delay_sec=15               # Throttle to avoid quota limits
    )
