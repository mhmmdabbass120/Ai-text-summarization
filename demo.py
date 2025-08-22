#!/usr/bin/env python3
"""
Quick Demo of AI Text Studio
Showcases both summarization and paraphrasing capabilities
"""

from text_summarizer import TextSummarizer, TextParaphraser

def main():
    print("✨" * 50)
    print("🚀 AI Text Studio Demo")
    print("✨" * 50)
    
    # Sample text for demonstration
    sample_text = """
    Artificial Intelligence (AI) has revolutionized numerous industries and continues to transform how we live and work. 
    Machine learning algorithms can now process vast amounts of data to identify patterns and make predictions that were 
    previously impossible. From healthcare diagnostics to autonomous vehicles, AI applications are becoming increasingly 
    sophisticated and widespread. However, this rapid advancement also raises important questions about ethics, privacy, 
    and the future of human employment. As we continue to develop more powerful AI systems, it's crucial that we consider 
    both the tremendous benefits and potential risks associated with this technology.
    """
    
    print(f"\n📄 Original Text ({len(sample_text.split())} words):")
    print("=" * 60)
    print(sample_text.strip())
    
    # Initialize models
    print("\n🔄 Loading AI models...")
    try:
        # Use smaller models for demo
        summarizer = TextSummarizer("sshleifer/distilbart-cnn-12-6")
        paraphraser = TextParaphraser("ramsrigouthamg/t5_paraphraser")
        
        # Demonstrate summarization
        print("\n📋 SUMMARIZATION")
        print("=" * 60)
        summary = summarizer.summarize(sample_text, max_length=100, min_length=20)
        print(f"Summary ({len(summary.split())} words): {summary}")
        
        # Demonstrate paraphrasing
        print("\n✨ PARAPHRASING")
        print("=" * 60)
        paraphrases = paraphraser.paraphrase(sample_text, num_return_sequences=2)
        
        for i, paraphrase in enumerate(paraphrases, 1):
            print(f"Paraphrase {i} ({len(paraphrase.split())} words): {paraphrase}")
            if i < len(paraphrases):
                print()
        
        # Demonstrate combined processing
        print("\n🚀 COMBINED PROCESSING")
        print("=" * 60)
        print("Step 1: Summarizing...")
        summary = summarizer.summarize(sample_text, max_length=80)
        print(f"Summary: {summary}")
        
        print("\nStep 2: Paraphrasing the summary...")
        paraphrased_summary = paraphraser.paraphrase(summary, num_return_sequences=1)[0]
        print(f"Paraphrased Summary: {paraphrased_summary}")
        
        # Show compression stats
        original_words = len(sample_text.split())
        summary_words = len(summary.split())
        compression_ratio = (1 - summary_words / original_words) * 100
        
        print("\n📊 STATISTICS")
        print("=" * 60)
        print(f"Original text: {original_words} words")
        print(f"Summary: {summary_words} words")
        print(f"Compression: {compression_ratio:.1f}%")
        print(f"Models used: DistilBART + T5 Paraphraser")
        
        print("\n🎉 Demo completed successfully!")
        print("\nTo try the full experience:")
        print("• Web UI: streamlit run streamlit_app.py")
        print("• CLI: python text_summarizer.py --interactive --mode both")
        
    except Exception as e:
        print(f"\n❌ Error during demo: {e}")
        print("\nTo fix this, make sure you have:")
        print("1. Installed requirements: pip install -r requirements.txt")
        print("2. Stable internet connection for model download")
        print("3. Sufficient RAM (4GB+ recommended)")

if __name__ == "__main__":
    main()


