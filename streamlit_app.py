#!/usr/bin/env python3
"""
Modern AI Text Processing Studio - Streamlit Web Interface
✨ Summarization & Paraphrasing with style ✨
Run with: streamlit run streamlit_app.py
"""

import streamlit as st
import sys
import os
import time
import json
from text_summarizer import TextSummarizer, TextParaphraser

# Configure page - must be first Streamlit command
st.set_page_config(
    page_title="AI Text Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/your-repo',
        'Report a bug': "https://github.com/your-repo/issues",
        'About': "# AI Text Studio\nPowered by Hugging Face Transformers"
    }
)

# Custom CSS for modern, sexy design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main {
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main Header */
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { filter: drop-shadow(0 0 5px rgba(102, 126, 234, 0.3)); }
        to { filter: drop-shadow(0 0 20px rgba(102, 126, 234, 0.6)); }
    }
    
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #64748b;
        margin-bottom: 3rem;
        font-weight: 300;
    }
    
    /* Modern Cards */
    .modern-card {
        background: linear-gradient(145deg, #ffffff 0%, #f8fafc 100%);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .modern-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 30px 80px rgba(0, 0, 0, 0.15);
    }
    
    /* Gradient Buttons */
    .gradient-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        border-radius: 15px;
        padding: 0.75rem 2rem;
        color: white;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s ease;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .gradient-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4);
    }
    
    /* Result Containers */
    .result-container {
        background: linear-gradient(145deg, #f1f5f9 0%, #e2e8f0 100%);
        border-radius: 15px;
        padding: 1.5rem;
        border-left: 5px solid #667eea;
        margin: 1rem 0;
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .summary-container {
        border-left-color: #10b981;
        background: linear-gradient(145deg, #f0fdf4 0%, #dcfce7 100%);
    }
    
    .paraphrase-container {
        border-left-color: #f59e0b;
        background: linear-gradient(145deg, #fffbeb 0%, #fef3c7 100%);
    }
    
    /* Metrics Cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        padding: 1rem;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: scale(1.05);
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        display: block;
    }
    
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Sidebar Styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Progress Bar */
    .progress-container {
        background: #e2e8f0;
        border-radius: 10px;
        overflow: hidden;
        height: 8px;
        margin: 1rem 0;
    }
    
    .progress-bar {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        height: 100%;
        border-radius: 10px;
        transition: width 0.3s ease;
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.7; }
        100% { opacity: 1; }
    }
    
    /* Model Info Cards */
    .model-info {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        font-size: 0.9rem;
        margin: 1rem 0;
    }
    
    /* Toggle Switches */
    .toggle-container {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin: 1rem 0;
    }
    
    /* Example Cards */
    .example-card {
        background: linear-gradient(135deg, #fef7cd 0%, #fbbf24 100%);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
        border: 2px solid transparent;
    }
    
    .example-card:hover {
        border-color: #f59e0b;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(245, 158, 11, 0.3);
    }
    
    /* Loading Animation */
    .loading-animation {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem;
    }
    
    .spinner {
        width: 40px;
        height: 40px;
        border: 4px solid #e2e8f0;
        border-top: 4px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Floating Action Button */
    .fab {
        position: fixed;
        bottom: 20px;
        right: 20px;
        width: 60px;
        height: 60px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 1.5rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
        cursor: pointer;
        transition: all 0.3s ease;
        z-index: 1000;
    }
    
    .fab:hover {
        transform: scale(1.1);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.6);
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        .modern-card {
            padding: 1rem;
            margin: 0.5rem 0;
        }
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    """Load and cache both models."""
    return {
        'summarizer_models': {
            "BART (Recommended)": "facebook/bart-large-cnn",
            "DistilBART (Faster)": "sshleifer/distilbart-cnn-12-6",
            "T5 Small": "t5-small",
            "Pegasus": "google/pegasus-xsum"
        },
        'paraphraser_models': {
            "Pegasus Paraphrase (Recommended)": "tuner007/pegasus_paraphrase",
            "T5 Paraphrase": "Vamsi/T5_Paraphrase_Paws",
            "T5 Paraphraser": "ramsrigouthamg/t5_paraphraser",
            "ChatGPT Style T5": "humarin/chatgpt_paraphraser_on_T5_base"
        }
    }

@st.cache_resource
def get_summarizer(model_name):
    """Load and cache summarizer model."""
    return TextSummarizer(model_name)

@st.cache_resource  
def get_paraphraser(model_name):
    """Load and cache paraphraser model."""
    return TextParaphraser(model_name)

def show_loading_animation(text="Processing..."):
    """Show beautiful loading animation."""
    return st.markdown(f"""
    <div class="loading-animation">
        <div style="text-align: center;">
            <div class="spinner"></div>
            <p style="margin-top: 1rem; color: #667eea; font-weight: 500;">{text}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def create_metric_card(value, label, color="primary"):
    """Create beautiful metric cards."""
    colors = {
        "primary": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "success": "linear-gradient(135deg, #10b981 0%, #059669 100%)",
        "warning": "linear-gradient(135deg, #f59e0b 0%, #d97706 100%)",
        "info": "linear-gradient(135deg, #06b6d4 0%, #0891b2 100%)"
    }
    
    return f"""
    <div class="metric-card" style="background: {colors.get(color, colors['primary'])};">
        <span class="metric-value">{value}</span>
        <span class="metric-label">{label}</span>
    </div>
    """

def main():
    # Header
    st.markdown('<h1 class="main-header">✨ AI Text Studio</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Transform your text with AI-powered summarization and paraphrasing</p>', unsafe_allow_html=True)
    
    # Load models configuration
    models = load_models()
    
    # Sidebar Configuration
    with st.sidebar:
        st.markdown("## ⚙️ Configuration")
        
        # Mode Selection with beautiful radio buttons
        st.markdown("### 🎯 Processing Mode")
        processing_mode = st.radio(
            "",
            ["🔍 Summarize Only", "✨ Paraphrase Only", "🚀 Both"],
            help="Choose what you want to do with your text"
        )
        
        mode = processing_mode.split()[1].lower()
        
        # Model Selection
        summarizer = None
        paraphraser = None
        
        if mode in ["summarize", "both"]:
            st.markdown("### 📊 Summarization Model")
            selected_sum_model = st.selectbox(
                "",
                options=list(models['summarizer_models'].keys()),
                key="sum_model",
                help="Different models excel at different types of text"
            )
            
            sum_model_name = models['summarizer_models'][selected_sum_model]
            
            with st.spinner("Loading summarization model..."):
                summarizer = get_summarizer(sum_model_name)
        
        if mode in ["paraphrase", "both"]:
            st.markdown("### ✨ Paraphrasing Model")
            selected_para_model = st.selectbox(
                "",
                options=list(models['paraphraser_models'].keys()),
                key="para_model",
                help="Each model has a different style of paraphrasing"
            )
            
            para_model_name = models['paraphraser_models'][selected_para_model]
            
            with st.spinner("Loading paraphrasing model..."):
                paraphraser = get_paraphraser(para_model_name)
        
        # Parameters
        st.markdown("### 🎛️ Parameters")
        
        if mode in ["summarize", "both"]:
            max_length = st.slider("Summary Max Length", 50, 500, 150, 10)
            min_length = st.slider("Summary Min Length", 10, 100, 30, 5)
        
        if mode in ["paraphrase", "both"]:
            num_paraphrases = st.slider("Number of Paraphrases", 1, 5, 1)
            creativity = st.slider("Creativity Level", 0.5, 2.0, 1.2, 0.1)
        
        # Model Info
        st.markdown("### 📋 Model Information")
        
        if summarizer:
            info = summarizer.get_model_info()
            st.markdown(f"""
            <div class="model-info">
                <strong>Summarization:</strong><br>
                📦 {info['model_name']}<br>
                💻 {info['device']}
            </div>
            """, unsafe_allow_html=True)
        
        if paraphraser:
            info = paraphraser.get_model_info()
            st.markdown(f"""
            <div class="model-info">
                <strong>Paraphrasing:</strong><br>
                📦 {info['model_name']}<br>
                💻 {info['device']}
            </div>
            """, unsafe_allow_html=True)
    
    # Main Content Area
    col1, col2 = st.columns([1, 1], gap="large")
    
    # Input Section
    with col1:
        st.markdown("""
        <div class="modern-card">
            <h2 style="color: #1e293b; margin-bottom: 1rem;">📝 Input Text</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Input method tabs
        input_tab1, input_tab2, input_tab3 = st.tabs(["✍️ Type/Paste", "📁 Upload File", "🎯 Examples"])
        
        text_to_process = ""
        
        with input_tab1:
            text_to_process = st.text_area(
                "",
                height=250,
                placeholder="Paste your text here... (articles, papers, emails, etc.)",
                help="Enter the text you want to process"
            )
        
        with input_tab2:
            uploaded_file = st.file_uploader(
                "Choose a text file",
                type=['txt', 'md'],
                help="Upload a .txt or .md file"
            )
            
            if uploaded_file is not None:
                try:
                    text_to_process = uploaded_file.read().decode('utf-8')
                    st.success(f"✅ File uploaded! ({len(text_to_process.split())} words)")
                    
                    with st.expander("👀 Preview"):
                        preview = text_to_process[:500] + "..." if len(text_to_process) > 500 else text_to_process
                        st.text(preview)
                        
                except Exception as e:
                    st.error(f"❌ Error reading file: {str(e)}")
        
        with input_tab3:
            example_texts = {
                "🗞️ News Article": """
                Scientists have discovered a new species of deep-sea fish in the Pacific Ocean's Mariana Trench. The fish, named Pseudoliparis swirei, was found at a depth of 8,178 meters, breaking the previous record for the deepest living fish ever recorded. This remarkable discovery showcases several unique adaptations that allow the fish to survive in extreme pressure and complete darkness. Researchers used state-of-the-art submersibles and high-definition cameras to capture unprecedented footage of the fish in its natural habitat. The discovery provides groundbreaking insights into how life can adapt to extreme environments and may have significant implications for understanding the possibility of life on other planets with harsh conditions.
                """,
                
                "🔬 Research Abstract": """
                Machine learning has fundamentally transformed the field of natural language processing, with recent advances in transformer architectures achieving unprecedented performance across diverse tasks. Models like BERT, GPT, and T5 have revolutionized text classification, question answering, and language generation through sophisticated attention mechanisms that capture long-range dependencies and contextual relationships. The pre-training paradigm, where models are initially trained on vast text corpora before task-specific fine-tuning, has proven remarkably effective. However, these advances raise critical questions about computational efficiency, environmental sustainability, and potential algorithmic biases that must be carefully addressed as we continue to push the boundaries of AI capabilities.
                """,
                
                "💼 Business Report": """
                The quarterly financial results demonstrate exceptional growth across all key performance indicators, with revenue increasing by 23% year-over-year to reach $2.4 billion. Market expansion into emerging economies contributed significantly to this growth, particularly in Southeast Asia where we established three new regional offices. Customer acquisition costs decreased by 15% while customer lifetime value increased by 31%, indicating improved efficiency in our marketing strategies and enhanced customer retention programs. The successful launch of our AI-powered analytics platform generated $180 million in new business, exceeding initial projections by 40%. Looking ahead, we anticipate continued growth driven by strategic partnerships and technological innovations in the artificial intelligence sector.
                """
            }
            
            for title, text in example_texts.items():
                if st.button(title, use_container_width=True):
                    st.session_state['example_text'] = text
                    st.rerun()
            
            # Load example if selected
            if 'example_text' in st.session_state:
                text_to_process = st.session_state['example_text']
                del st.session_state['example_text']
        
        # Input Statistics
        if text_to_process:
            word_count = len(text_to_process.split())
            char_count = len(text_to_process)
            
            col1_1, col1_2, col1_3 = st.columns(3)
            
            with col1_1:
                st.markdown(create_metric_card(word_count, "Words", "info"), unsafe_allow_html=True)
            with col1_2:
                st.markdown(create_metric_card(char_count, "Characters", "warning"), unsafe_allow_html=True)
            with col1_3:
                estimated_time = max(1, word_count // 100)
                st.markdown(create_metric_card(f"{estimated_time}s", "Est. Time", "success"), unsafe_allow_html=True)
    
    # Output Section
    with col2:
        st.markdown("""
        <div class="modern-card">
            <h2 style="color: #1e293b; margin-bottom: 1rem;">🎯 Results</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Process Button
        if st.button("🚀 Process Text", type="primary", use_container_width=True):
            if not text_to_process.strip():
                st.warning("⚠️ Please enter some text to process!")
            else:
                # Processing with beautiful animations
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    if mode == "summarize":
                        status_text.markdown("🔄 **Summarizing your text...**")
                        progress_bar.progress(50)
                        
                        summary = summarizer.summarize(
                            text_to_process,
                            max_length=max_length,
                            min_length=min_length
                        )
                        progress_bar.progress(100)
                        status_text.empty()
                        
                        # Display Results
                        st.markdown(f"""
                        <div class="result-container summary-container">
                            <h4>📋 Summary</h4>
                            <p>{summary}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Summary Statistics
                        summary_words = len(summary.split())
                        original_words = len(text_to_process.split())
                        compression_ratio = (1 - summary_words / original_words) * 100
                        
                        col2_1, col2_2, col2_3 = st.columns(3)
                        with col2_1:
                            st.markdown(create_metric_card(summary_words, "Summary Words", "success"), unsafe_allow_html=True)
                        with col2_2:
                            st.markdown(create_metric_card(f"{compression_ratio:.1f}%", "Compression", "warning"), unsafe_allow_html=True)
                        with col2_3:
                            st.markdown(create_metric_card(original_words, "Original Words", "info"), unsafe_allow_html=True)
                        
                        # Download Button
                        st.download_button(
                            label="📥 Download Summary",
                            data=summary,
                            file_name="summary.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    elif mode == "paraphrase":
                        status_text.markdown("✨ **Paraphrasing your text...**")
                        progress_bar.progress(50)
                        
                        paraphrases = paraphraser.paraphrase(
                            text_to_process,
                            num_return_sequences=num_paraphrases,
                            temperature=creativity
                        )
                        progress_bar.progress(100)
                        status_text.empty()
                        
                        # Display Results
                        for i, paraphrase in enumerate(paraphrases, 1):
                            st.markdown(f"""
                            <div class="result-container paraphrase-container">
                                <h4>✨ Paraphrase {i if len(paraphrases) > 1 else ""}</h4>
                                <p>{paraphrase}</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Download Button
                        combined_paraphrases = "\n\n".join([f"Paraphrase {i}: {p}" for i, p in enumerate(paraphrases, 1)])
                        st.download_button(
                            label="📥 Download Paraphrases",
                            data=combined_paraphrases,
                            file_name="paraphrases.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    elif mode == "both":
                        # Summarize first
                        status_text.markdown("🔄 **Step 1: Summarizing...**")
                        progress_bar.progress(25)
                        
                        summary = summarizer.summarize(
                            text_to_process,
                            max_length=max_length,
                            min_length=min_length
                        )
                        
                        progress_bar.progress(50)
                        status_text.markdown("✨ **Step 2: Paraphrasing summary...**")
                        
                        paraphrases = paraphraser.paraphrase(
                            summary,
                            num_return_sequences=num_paraphrases,
                            temperature=creativity
                        )
                        
                        progress_bar.progress(100)
                        status_text.empty()
                        
                        # Display Results
                        st.markdown(f"""
                        <div class="result-container summary-container">
                            <h4>📋 Original Summary</h4>
                            <p>{summary}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        for i, paraphrase in enumerate(paraphrases, 1):
                            st.markdown(f"""
                            <div class="result-container paraphrase-container">
                                <h4>✨ Paraphrased Version {i if len(paraphrases) > 1 else ""}</h4>
                                <p>{paraphrase}</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Combined Download
                        combined_results = f"Original Summary:\n{summary}\n\n" + "\n\n".join([f"Paraphrased Version {i}: {p}" for i, p in enumerate(paraphrases, 1)])
                        st.download_button(
                            label="📥 Download All Results",
                            data=combined_results,
                            file_name="ai_processed_text.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    progress_bar.empty()
                    
                except Exception as e:
                    progress_bar.empty()
                    status_text.empty()
                    st.error(f"❌ Error processing text: {str(e)}")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <h3 style="color: #667eea; margin-bottom: 1rem;">🚀 Ready to transform your text?</h3>
        <p style="color: #64748b; font-size: 1.1rem;">
            Powered by <strong>Hugging Face Transformers</strong> • 
            Built with <strong>Streamlit</strong> • 
            Made with ❤️ for the AI community
        </p>
        <div style="margin-top: 1rem;">
            <span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;">
                ✨ Free • Open Source • Privacy-First
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Floating Action Button for tips
    st.markdown("""
    <div class="fab" onclick="alert('💡 Tips:\\n\\n• Use shorter texts for faster processing\\n• Try different models for varied results\\n• Adjust creativity for different paraphrasing styles\\n• Combine both modes for maximum value!')">
        💡
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()