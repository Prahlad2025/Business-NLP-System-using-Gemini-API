import os
from config import GeminiConfig
from fpdf import FPDF

class MarketingCopyGenerator:
    def __init__(self):
        self.config = GeminiConfig()
        self.model = self.config.get_generative_model()
    
    def generate_marketing_copy(self, product_info, campaign_type="email"):
        """
        Generate marketing copy for various campaign types.
        """
        templates = {
            "email": {"structure": "Subject line, greeting, value proposition, features, call-to-action",
                      "tone": "professional but engaging", "length": "150-200 words"},
            "social": {"structure": "Hook, value proposition, call-to-action, hashtags",
                       "tone": "casual and energetic", "length": "50-100 words"},
            "landing_page": {"structure": "Headline, subheadline, benefits, features, testimonial placeholder, CTA",
                             "tone": "confident and persuasive", "length": "300-400 words"},
            "ad_copy": {"structure": "Headline, description, call-to-action",
                        "tone": "direct and compelling", "length": "25-50 words"}
        }

        template = templates.get(campaign_type, templates["email"])

        prompt = f"""
You are a senior marketing copywriter creating {campaign_type} copy.

Product Info:
- Name: {product_info.get('name')}
- Category: {product_info.get('category')}
- Features: {', '.join(product_info.get('features', []))}
- Target Audience: {product_info.get('target_audience')}
- Unique Value Proposition: {product_info.get('value_proposition')}
- Price Point: {product_info.get('price_point')}

Requirements:
- Structure: {template['structure']}
- Tone: {template['tone']}
- Length: {template['length']}
- Include emotional triggers, urgency, benefits, power words, active voice.

Generate compelling copy that drives action.
"""
        response = self.model.generate_content(prompt)
        return response.text

    def save_copy_to_pdf(self, campaign_copy_dict, filename="marketing_copy.pdf"):
        pdf = FPDF()
        pdf.add_page()

        # Path to DejaVuSans TTF
        font_path = os.path.join(os.path.dirname(__file__), "DejaVuSans.ttf")
        if not os.path.exists(font_path):
            print(f"Font file not found: {font_path}. Please download DejaVuSans.ttf")
            return

        pdf.add_font("DejaVu", "", font_path, uni=True)
        pdf.add_font("DejaVu", "B", font_path, uni=True)

        for campaign_type, copy_text in campaign_copy_dict.items():
            pdf.set_font("DejaVu", "B", 14)
            pdf.cell(0, 10, f"{campaign_type.upper()} COPY", ln=True)
            pdf.set_font("DejaVu", "", 12)
            pdf.multi_cell(0, 8, copy_text)
            pdf.ln(5)

        pdf.output(filename)
        print(f"\n✅ Marketing copy PDF generated: {filename}")


if __name__ == "__main__":
    generator = MarketingCopyGenerator()

    print("Enter Product Details for Marketing Copy Generation:")
    name = input("Product Name: ").strip()
    category = input("Category: ").strip()
    features = input("Features (comma-separated): ").strip().split(",")
    target_audience = input("Target Audience: ").strip()
    value_proposition = input("Unique Value Proposition: ").strip()
    price_point = input("Price Point: ").strip()

    product_info = {
        "name": name,
        "category": category,
        "features": [f.strip() for f in features],
        "target_audience": target_audience,
        "value_proposition": value_proposition,
        "price_point": price_point
    }

    campaign_copy_dict = {}
    for campaign_type in ["email", "social", "landing_page", "ad_copy"]:
        print(f"\nGenerating {campaign_type} copy...")
        copy = generator.generate_marketing_copy(product_info, campaign_type)
        campaign_copy_dict[campaign_type] = copy

    # Save to PDF
    generator.save_copy_to_pdf(campaign_copy_dict)
