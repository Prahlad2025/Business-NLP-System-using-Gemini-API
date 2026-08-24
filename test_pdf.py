from business_document_analyzer import BusinessDocumentAnalyzer

if __name__ == "__main__":
    analyzer = BusinessDocumentAnalyzer()
    pdf_path = "samples/business_report.pdf"  # Update path as needed

    # --- COMPREHENSIVE ANALYSIS ---
    print("\n--- COMPREHENSIVE BUSINESS ANALYSIS ---\n")
    comprehensive_text = analyzer.analyze_pdf(pdf_path, "comprehensive")
    print(comprehensive_text)

    # --- ACTION ITEMS ---
    print("\n--- EXTRACTED ACTION ITEMS ---\n")
    action_items = analyzer.extract_pdf_action_items(pdf_path)
    print(action_items)

    # --- EXECUTIVE SUMMARY ---
    print("\n--- EXECUTIVE SUMMARY ---\n")
    summary_text = analyzer.summarize_pdf(pdf_path)
    print(summary_text)
