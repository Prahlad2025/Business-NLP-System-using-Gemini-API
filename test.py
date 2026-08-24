from config import GeminiConfig

try:
    cfg = GeminiConfig()
    print("✅ API key loaded successfully!")
    print("🔑 Key starts with:", cfg.api_key[:8] + "******")

    model = cfg.get_generative_model()
    response = model.generate_content("Hello! This is a test.")
    print("\nModel Response:")
    print(response.text)

except Exception as e:
    print("❌ Error:", e)
