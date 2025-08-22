# ✨ AI Text Studio

A free, powerful text processing suite featuring AI-powered **summarization** and **paraphrasing** tools. Built with Hugging Face Transformers, this project offers both elegant web interface and command-line tools for transforming your text with state-of-the-art AI models.

## ✨ Features

### 🎯 Core Capabilities
- **📝 Text Summarization**: Condense long texts into concise summaries
- **✨ Text Paraphrasing**: Rewrite text while preserving meaning
- **🚀 Dual Mode**: Process text with both summarization and paraphrasing combined

### 🧠 AI Models
- **📊 Summarization**: BART, T5, DistilBART, Pegasus models
- **✨ Paraphrasing**: Pegasus Paraphrase, T5 variants, ChatGPT-style models
- **🆓 Free to Use**: All models are open-source and run locally

### 💻 Multiple Interfaces
- **🎨 Modern Web UI**: Beautiful, responsive interface with animations
- **⌨️ Command-line Tool**: Powerful CLI for batch processing
- **📁 File Support**: Process text files directly
- **🔄 Interactive Mode**: Real-time text processing

### ⚡ Performance & Quality
- **🚀 Smart Text Chunking**: Handles long texts intelligently
- **🎮 GPU Support**: Automatic GPU acceleration when available
- **📊 Real-time Metrics**: Word count, compression ratio, processing time
- **🎛️ Customizable**: Adjust length, creativity, and model parameters

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the files to your directory
# Install dependencies
pip install -r requirements.txt
```

### 2. Command Line Usage

**Basic summarization:**
```bash
python text_summarizer.py --text "Your long text here..." --mode summarize
```

**Text paraphrasing:**
```bash
python text_summarizer.py --text "Your text here..." --mode paraphrase --num-paraphrases 3
```

**Both summarization and paraphrasing:**
```bash
python text_summarizer.py --text "Your text here..." --mode both
```

**Process a file:**
```bash
python text_summarizer.py --file article.txt --mode summarize
```

**Interactive mode:**
```bash
python text_summarizer.py --interactive --mode both
```

**Custom models and parameters:**
```bash
python text_summarizer.py --text "Your text" \
    --mode both \
    --summarize-model "t5-small" \
    --paraphrase-model "Vamsi/T5_Paraphrase_Paws" \
    --max-length 200 \
    --num-paraphrases 2
```

### 3. Web Interface

Launch the beautiful web interface:
```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501`

## 🧠 Available Models

### 📊 Summarization Models

| Model | Description | Best For | Speed |
|-------|-------------|----------|-------|
| **facebook/bart-large-cnn** | Default, most accurate | News articles, general text | Medium |
| **sshleifer/distilbart-cnn-12-6** | Faster, smaller version | Quick summaries | Fast |
| **t5-small** | Google's T5 model | Various text types | Fast |
| **google/pegasus-xsum** | Specialized for abstractive summarization | Creative summarization | Medium |

### ✨ Paraphrasing Models

| Model | Description | Best For | Speed |
|-------|-------------|----------|-------|
| **tuner007/pegasus_paraphrase** | Default, well-balanced | General paraphrasing | Medium |
| **Vamsi/T5_Paraphrase_Paws** | High-quality paraphrases | Academic/formal text | Medium |
| **ramsrigouthamg/t5_paraphraser** | Simple and effective | Quick paraphrasing | Fast |
| **humarin/chatgpt_paraphraser_on_T5_base** | ChatGPT-style rewriting | Conversational text | Medium |

## 📋 Command Line Options

```
python text_summarizer.py [OPTIONS]

Options:
  --text, -t TEXT                    Text to process directly
  --file, -f FILE                    File containing text to process
  --mode MODE                        Processing mode: summarize, paraphrase, both (default: summarize)
  --summarize-model MODEL            Model for summarization (default: facebook/bart-large-cnn)
  --paraphrase-model MODEL           Model for paraphrasing (default: tuner007/pegasus_paraphrase)
  --max-length INT                   Maximum length of output (default: 150)
  --min-length INT                   Minimum length of summary (default: 30)
  --num-paraphrases INT              Number of paraphrases to generate (default: 1)
  --interactive, -i                  Run in interactive mode
  --help                             Show help message
```

## 🌐 Web Interface Features

### 🎨 Modern Design
- **Beautiful UI**: Gradient backgrounds, animations, and modern styling
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Dark/Light Elements**: Elegant color schemes and typography
- **Interactive Animations**: Hover effects, loading animations, and transitions

### 🚀 Functionality
- **Dual Mode Processing**: Summarize, paraphrase, or both simultaneously
- **Model Selection**: Easy dropdowns for both summarization and paraphrasing models
- **File Upload**: Drag and drop text files for processing
- **Live Preview**: See your text before processing
- **Real-time Metrics**: Word count, compression ratio, processing time
- **Progress Tracking**: Beautiful progress bars with status updates
- **Download Results**: Save summaries and paraphrases as text files
- **Example Texts**: Pre-loaded examples (news, research, business)
- **Parameter Control**: Adjust creativity, length, and number of outputs

## 💡 Usage Examples

### Example 1: News Article Summarization
```bash
python text_summarizer.py --mode summarize --text "Scientists have made a breakthrough discovery in quantum computing. The new quantum processor can perform calculations that would take classical computers thousands of years to complete. This advancement brings us closer to solving complex problems in cryptography, drug discovery, and climate modeling. The research team used a novel approach involving superconducting qubits and advanced error correction techniques."
```

**Output:** *🔄 Summarizing...*
*📋 Summary: Scientists have made a breakthrough in quantum computing with a new processor that can perform calculations taking classical computers thousands of years. The advancement brings us closer to solving complex problems in cryptography, drug discovery and climate modeling using superconducting qubits and error correction techniques.*

### Example 2: Text Paraphrasing
```bash
python text_summarizer.py --mode paraphrase --num-paraphrases 2 --text "The company reported strong quarterly earnings with revenue increasing by 15% compared to last year."
```

**Output:** *🔄 Paraphrasing...*
*✨ Paraphrases:*
*1. The firm announced robust quarterly results, showing a 15% revenue growth from the previous year.*
*2. Strong quarterly performance was reported by the company, with revenues up 15% year-over-year.*

### Example 3: Combined Processing
```bash
python text_summarizer.py --mode both --file long_article.txt --max-length 100 --num-paraphrases 2
```

**Output:** *🔄 Summarizing... ✨ Paraphrasing summary...*
*📋 Summary: [condensed version]*
*✨ Paraphrased Summaries: [2 rewritten versions]*

### Example 4: Interactive Mode with Model Selection
```bash
python text_summarizer.py --interactive --mode both --paraphrase-model "Vamsi/T5_Paraphrase_Paws"
```

### Example 5: Batch Processing Research Papers
```bash
python text_summarizer.py --file research_paper.txt --mode summarize --max-length 200 --summarize-model "google/pegasus-xsum"
```

## 🔧 Technical Details

### System Requirements
- Python 3.7+
- 4GB+ RAM (8GB recommended)
- Internet connection for initial model download
- Optional: NVIDIA GPU with CUDA for faster processing

### Model Sizes

**Summarization Models:**
- **BART-large-cnn**: ~1.6GB
- **DistilBART**: ~600MB
- **T5-small**: ~240MB
- **Pegasus**: ~2.3GB

**Paraphrasing Models:**
- **Pegasus Paraphrase**: ~2.3GB
- **T5 Paraphrase**: ~850MB
- **T5 Paraphraser**: ~240MB
- **ChatGPT T5**: ~850MB

### Performance
- **CPU Processing**: 10-30 seconds per operation
- **GPU Processing**: 2-5 seconds per operation
- **Batch Processing**: Multiple operations in sequence
- **Text Handling**: Automatically chunks texts up to 1024 tokens
- **Memory Usage**: Efficient model caching for repeated use

## 🛠️ Troubleshooting

### Common Issues

**1. Model download fails:**
```bash
# Check internet connection and try smaller models
python text_summarizer.py --mode summarize --summarize-model "sshleifer/distilbart-cnn-12-6"
python text_summarizer.py --mode paraphrase --paraphrase-model "ramsrigouthamg/t5_paraphraser"
```

**2. Out of memory error:**
```bash
# Use smaller models or reduce parameters
python text_summarizer.py --mode summarize --summarize-model "t5-small" --max-length 100
python text_summarizer.py --mode paraphrase --paraphrase-model "ramsrigouthamg/t5_paraphraser"
```

**3. Slow performance:**
```bash
# Use faster models
python text_summarizer.py --mode both \
    --summarize-model "sshleifer/distilbart-cnn-12-6" \
    --paraphrase-model "ramsrigouthamg/t5_paraphraser"
```

**4. Poor paraphrasing quality:**
```bash
# Try different models or adjust creativity
python text_summarizer.py --mode paraphrase \
    --paraphrase-model "Vamsi/T5_Paraphrase_Paws" \
    --num-paraphrases 3
```

### GPU Setup (Optional)
To use GPU acceleration:
1. Install CUDA toolkit
2. Install PyTorch with CUDA support:
   ```bash
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

## 📈 Tips for Best Results

### 📊 Summarization Tips

1. **Choose the right model**:
   - News articles → BART
   - Academic papers → T5 or Pegasus
   - Quick summaries → DistilBART

2. **Optimize length parameters**:
   - Short texts: max_length=100, min_length=20
   - Long articles: max_length=200, min_length=50

3. **Content-specific strategies**:
   - Technical papers → Use Pegasus for abstractive summaries
   - News articles → BART excels at factual condensation
   - General text → T5 provides balanced results

### ✨ Paraphrasing Tips

1. **Model selection by purpose**:
   - Academic/formal text → Vamsi/T5_Paraphrase_Paws
   - General paraphrasing → tuner007/pegasus_paraphrase
   - Quick rewrites → ramsrigouthamg/t5_paraphraser
   - Conversational style → ChatGPT T5 model

2. **Parameter optimization**:
   - Generate multiple versions (num_paraphrases=3-5)
   - Adjust creativity for varied styles
   - Use "both" mode to paraphrase summaries

3. **Quality improvement**:
   - Break long texts into sentences
   - Remove unnecessary formatting first
   - Review and select best paraphrase variant

### 🚀 General Best Practices

1. **Pre-process your text**:
   - Remove unnecessary formatting
   - Ensure text is in clear, complete sentences
   - Split very long documents into sections

2. **Performance optimization**:
   - Use GPU when available
   - Cache models for repeated use
   - Process similar texts in batches

3. **Quality control**:
   - Compare outputs from different models
   - Use multiple paraphrases for variety
   - Combine summarization + paraphrasing for best results

## 🔮 Advanced Features

### Custom Model Integration
You can easily add new models by modifying the `TextSummarizer` class:

```python
# Add your model to the available models list
summarizer = TextSummarizer("your-custom-model-name")
```

### Batch Processing
Process multiple files at once:

```python
from text_summarizer import TextSummarizer

summarizer = TextSummarizer()
files = ["file1.txt", "file2.txt", "file3.txt"]

for file in files:
    with open(file, 'r') as f:
        text = f.read()
    summary = summarizer.summarize(text)
    print(f"{file}: {summary}")
```

## 📊 Comparison with Other Tools

| Feature | AI Text Studio | ChatGPT | Claude | Other Tools |
|---------|----------------|---------|--------|-------------|
| **Cost** | 🆓 Free | 💰 Paid API | 💰 Paid API | 💰 Varies |
| **Privacy** | 🔒 Local processing | ☁️ Cloud-based | ☁️ Cloud-based | ❓ Varies |
| **Summarization** | ✅ Multiple models | ✅ Good | ✅ Good | ❓ Limited |
| **Paraphrasing** | ✅ Multiple models | ✅ Good | ✅ Good | ❌ Rare |
| **Both Combined** | ✅ Yes | ❌ Manual | ❌ Manual | ❌ No |
| **Customization** | 🎛️ Full control | ❌ Limited | ❌ Limited | ❌ Limited |
| **Offline Use** | ✅ Yes (after download) | ❌ No | ❌ No | ❌ Usually No |
| **Model Choice** | 🔄 8+ models | ❌ Fixed | ❌ Fixed | ❌ Usually Fixed |
| **Web Interface** | 🎨 Modern UI | 🌐 Web only | 🌐 Web only | 📱 Varies |
| **CLI Support** | ⌨️ Full CLI | ❌ No | ❌ No | ❓ Limited |

## 🤝 Contributing

Feel free to contribute improvements:

1. **🤖 Model Integration**: Add support for new summarization/paraphrasing models
2. **🎨 UI Enhancements**: Improve the web interface with new features
3. **📄 Export Formats**: Add PDF, Word, or other output formats
4. **⚡ Performance**: Optimize processing speed and memory usage
5. **🌍 Language Support**: Add multilingual capabilities
6. **🔧 Features**: New processing modes, batch operations, or integrations

## 📄 License

This project uses open-source models and libraries. Check individual model licenses on Hugging Face.

## 🙏 Acknowledgments

- **🤗 Hugging Face** for providing free transformer models and the transformers library
- **🎨 Streamlit** for the amazing web framework that powers our modern UI
- **🔥 PyTorch** for the robust deep learning backend
- **🧠 Research Teams** behind BART, T5, Pegasus, and paraphrasing models
- **👥 Open Source Community** for continuous improvements and contributions

---

## 🚀 Ready to Transform Your Text?

**Experience the Future of Text Processing! ✨**

*Whether you need to condense lengthy articles or rewrite content with fresh perspectives, AI Text Studio has you covered. Powered by cutting-edge AI models, beautiful modern interface, and completely free to use - all running securely on your own machine.*

### 🎯 Get Started in 3 Simple Steps:
1. **📥 Install**: `pip install -r requirements.txt`  
2. **🚀 Launch**: `streamlit run streamlit_app.py`  
3. **✨ Transform**: Upload, paste, or type your text and watch the magic happen!

---

**Happy Text Transforming! 🎉✨**
