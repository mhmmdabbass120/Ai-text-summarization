#!/usr/bin/env python3
"""
Text Summarization and Paraphrasing using Hugging Face Transformers
Free models: BART, T5, DistilBART, Pegasus
"""

import argparse
import sys
import re
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch

class TextSummarizer:
    def __init__(self, model_name="facebook/bart-large-cnn"):
        """
        Initialize the text summarizer with a pre-trained model.
        
        Popular free models:
        - facebook/bart-large-cnn (default)
        - t5-small
        - sshleifer/distilbart-cnn-12-6
        - google/pegasus-xsum
        """
        self.model_name = model_name
        print(f"Loading model: {model_name}")
        
        try:
            # Use pipeline for simplicity
            self.summarizer = pipeline(
                "summarization",
                model=model_name,
                tokenizer=model_name,
                device=0 if torch.cuda.is_available() else -1  # Use GPU if available
            )
            print("Model loaded successfully!")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Falling back to distilbart-cnn-12-6...")
            self.model_name = "sshleifer/distilbart-cnn-12-6"
            self.summarizer = pipeline(
                "summarization",
                model=self.model_name,
                tokenizer=self.model_name,
                device=0 if torch.cuda.is_available() else -1
            )

    def summarize(self, text, max_length=150, min_length=30, do_sample=False):
        """
        Summarize the given text.
        
        Args:
            text (str): Input text to summarize
            max_length (int): Maximum length of summary
            min_length (int): Minimum length of summary
            do_sample (bool): Whether to use sampling
            
        Returns:
            str: Summarized text
        """
        if not text.strip():
            return "No text provided for summarization."
        
        try:
            # Split long texts into chunks if needed
            max_chunk_length = 1024  # Most models have token limits
            
            if len(text.split()) > max_chunk_length:
                chunks = self._split_text(text, max_chunk_length)
                summaries = []
                
                for chunk in chunks:
                    summary = self.summarizer(
                        chunk,
                        max_length=max_length // len(chunks),
                        min_length=min_length // len(chunks),
                        do_sample=do_sample
                    )
                    summaries.append(summary[0]['summary_text'])
                
                # Combine and re-summarize if needed
                combined_summary = " ".join(summaries)
                if len(combined_summary.split()) > max_length:
                    final_summary = self.summarizer(
                        combined_summary,
                        max_length=max_length,
                        min_length=min_length,
                        do_sample=do_sample
                    )
                    return final_summary[0]['summary_text']
                return combined_summary
            else:
                summary = self.summarizer(
                    text,
                    max_length=max_length,
                    min_length=min_length,
                    do_sample=do_sample
                )
                return summary[0]['summary_text']
                
        except Exception as e:
            return f"Error during summarization: {str(e)}"

    def _split_text(self, text, max_length):
        """Split text into chunks of maximum length."""
        words = text.split()
        chunks = []
        current_chunk = []
        
        for word in words:
            current_chunk.append(word)
            if len(current_chunk) >= max_length:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
        
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        
        return chunks

    def get_model_info(self):
        """Get information about the current model."""
        return {
            "model_name": self.model_name,
            "device": "GPU" if torch.cuda.is_available() else "CPU",
            "available_models": [
                "facebook/bart-large-cnn",
                "sshleifer/distilbart-cnn-12-6", 
                "t5-small",
                "google/pegasus-xsum"
            ]
        }

class TextParaphraser:
    def __init__(self, model_name="tuner007/pegasus_paraphrase"):
        """
        Initialize the text paraphraser with a pre-trained model.
        
        Popular free paraphrasing models:
        - tuner007/pegasus_paraphrase (default)
        - Vamsi/T5_Paraphrase_Paws
        - ramsrigouthamg/t5_paraphraser
        - humarin/chatgpt_paraphraser_on_T5_base
        """
        self.model_name = model_name
        print(f"Loading paraphrasing model: {model_name}")
        
        try:
            # Use text2text-generation pipeline for paraphrasing
            self.paraphraser = pipeline(
                "text2text-generation",
                model=model_name,
                tokenizer=model_name,
                device=0 if torch.cuda.is_available() else -1
            )
            print("Paraphrasing model loaded successfully!")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Falling back to ramsrigouthamg/t5_paraphraser...")
            self.model_name = "ramsrigouthamg/t5_paraphraser"
            self.paraphraser = pipeline(
                "text2text-generation",
                model=self.model_name,
                tokenizer=self.model_name,
                device=0 if torch.cuda.is_available() else -1
            )

    def paraphrase(self, text, max_length=None, num_return_sequences=1, do_sample=True, temperature=1.2):
        """
        Paraphrase the given text.
        
        Args:
            text (str): Input text to paraphrase
            max_length (int): Maximum length of paraphrase (auto-calculated if None)
            num_return_sequences (int): Number of paraphrases to generate
            do_sample (bool): Whether to use sampling
            temperature (float): Sampling temperature for creativity
            
        Returns:
            list: List of paraphrased texts
        """
        if not text.strip():
            return ["No text provided for paraphrasing."]
        
        try:
            # Calculate max_length based on input if not provided
            if max_length is None:
                input_length = len(text.split())
                max_length = min(max(input_length + 20, 50), 512)
            
            # Handle sentence-by-sentence paraphrasing for better results
            sentences = self._split_into_sentences(text)
            
            if len(sentences) > 1:
                # Paraphrase each sentence separately for better coherence
                paraphrased_sentences = []
                
                for sentence in sentences:
                    if len(sentence.strip()) < 10:  # Skip very short sentences
                        paraphrased_sentences.append(sentence)
                        continue
                    
                    # Format input based on model type
                    input_text = self._format_input(sentence.strip())
                    
                    result = self.paraphraser(
                        input_text,
                        max_length=min(len(sentence.split()) + 15, max_length),
                        num_return_sequences=1,
                        do_sample=do_sample,
                        temperature=temperature,
                        pad_token_id=self.paraphraser.tokenizer.eos_token_id
                    )
                    
                    paraphrased = result[0]['generated_text']
                    paraphrased_sentences.append(self._clean_output(paraphrased))
                
                return [" ".join(paraphrased_sentences)]
            
            else:
                # Single sentence or short text
                input_text = self._format_input(text.strip())
                
                results = self.paraphraser(
                    input_text,
                    max_length=max_length,
                    num_return_sequences=num_return_sequences,
                    do_sample=do_sample,
                    temperature=temperature,
                    pad_token_id=self.paraphraser.tokenizer.eos_token_id
                )
                
                paraphrases = []
                for result in results:
                    paraphrased = self._clean_output(result['generated_text'])
                    paraphrases.append(paraphrased)
                
                return paraphrases
                
        except Exception as e:
            return [f"Error during paraphrasing: {str(e)}"]

    def _format_input(self, text):
        """Format input text based on the model requirements."""
        # Different models have different input formats
        if "pegasus" in self.model_name.lower():
            return f"paraphrase: {text}"
        elif "t5" in self.model_name.lower():
            if "chatgpt" in self.model_name.lower():
                return f"paraphrase: {text}"
            else:
                return f"paraphrase: {text} </s>"
        else:
            return text

    def _clean_output(self, text):
        """Clean the generated output."""
        # Remove common artifacts
        text = text.replace("<s>", "").replace("</s>", "")
        text = text.replace("<pad>", "").replace("<unk>", "")
        
        # Remove repeated prefixes
        prefixes = ["paraphrase:", "paraphrase :", "Paraphrase:"]
        for prefix in prefixes:
            if text.lower().startswith(prefix.lower()):
                text = text[len(prefix):].strip()
        
        return text.strip()

    def _split_into_sentences(self, text):
        """Split text into sentences using simple regex."""
        # Simple sentence splitting - can be improved with more sophisticated methods
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Add back the punctuation to all but the last sentence
        for i in range(len(sentences) - 1):
            sentences[i] += "."
        
        return sentences

    def get_model_info(self):
        """Get information about the current paraphrasing model."""
        return {
            "model_name": self.model_name,
            "device": "GPU" if torch.cuda.is_available() else "CPU",
            "available_models": [
                "tuner007/pegasus_paraphrase",
                "Vamsi/T5_Paraphrase_Paws",
                "ramsrigouthamg/t5_paraphraser",
                "humarin/chatgpt_paraphraser_on_T5_base"
            ]
        }

def main():
    parser = argparse.ArgumentParser(description="Text Summarization and Paraphrasing using Hugging Face")
    parser.add_argument("--text", "-t", type=str, help="Text to process")
    parser.add_argument("--file", "-f", type=str, help="File containing text to process")
    parser.add_argument("--mode", type=str, choices=["summarize", "paraphrase", "both"], 
                        default="summarize", help="Processing mode")
    parser.add_argument("--summarize-model", type=str, default="facebook/bart-large-cnn",
                        help="Model to use for summarization")
    parser.add_argument("--paraphrase-model", type=str, default="tuner007/pegasus_paraphrase",
                        help="Model to use for paraphrasing")
    parser.add_argument("--max-length", type=int, default=150,
                        help="Maximum length of output")
    parser.add_argument("--min-length", type=int, default=30,
                        help="Minimum length of summary")
    parser.add_argument("--num-paraphrases", type=int, default=1,
                        help="Number of paraphrases to generate")
    parser.add_argument("--interactive", "-i", action="store_true",
                        help="Run in interactive mode")
    
    args = parser.parse_args()
    
    # Initialize models based on mode
    summarizer = None
    paraphraser = None
    
    if args.mode in ["summarize", "both"]:
        summarizer = TextSummarizer(args.summarize_model)
    
    if args.mode in ["paraphrase", "both"]:
        paraphraser = TextParaphraser(args.paraphrase_model)
    
    if args.interactive:
        # Interactive mode
        print(f"\n=== Interactive Text {args.mode.title()} ===")
        print("Commands: 'quit' to exit, 'info' for model information, 'mode' to change mode")
        print("=" * 60)
        
        current_mode = args.mode
        
        while True:
            print(f"\nEnter text to {current_mode} (current mode: {current_mode}):")
            text = input("> ")
            
            if text.lower() == 'quit':
                break
            elif text.lower() == 'info':
                if current_mode in ["summarize", "both"] and summarizer:
                    info = summarizer.get_model_info()
                    print(f"\nSummarization Model: {info['model_name']}")
                    print(f"Device: {info['device']}")
                
                if current_mode in ["paraphrase", "both"] and paraphraser:
                    info = paraphraser.get_model_info()
                    print(f"Paraphrasing Model: {info['model_name']}")
                    print(f"Device: {info['device']}")
                continue
            elif text.lower() == 'mode':
                print("Available modes: summarize, paraphrase, both")
                new_mode = input("Enter new mode: ").lower()
                if new_mode in ["summarize", "paraphrase", "both"]:
                    current_mode = new_mode
                    print(f"Mode changed to: {current_mode}")
                else:
                    print("Invalid mode!")
                continue
            
            if text.strip():
                process_text(text, current_mode, summarizer, paraphraser, args)
            else:
                print("Please enter some text to process.")
    
    elif args.file:
        # File mode
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                text = f.read()
            
            print(f"Processing content from: {args.file}")
            process_text(text, args.mode, summarizer, paraphraser, args)
            
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found.")
        except Exception as e:
            print(f"Error reading file: {e}")
    
    elif args.text:
        # Direct text mode
        process_text(args.text, args.mode, summarizer, paraphraser, args)
    
    else:
        # No input provided
        print("Please provide text using --text, --file, or use --interactive mode")
        print("Use --help for more options")

def process_text(text, mode, summarizer, paraphraser, args):
    """Process text based on the selected mode."""
    
    if mode == "summarize" and summarizer:
        print("\n🔄 Summarizing...")
        summary = summarizer.summarize(
            text,
            max_length=args.max_length,
            min_length=args.min_length
        )
        print(f"\n📋 Summary:\n{summary}")
    
    elif mode == "paraphrase" and paraphraser:
        print("\n🔄 Paraphrasing...")
        paraphrases = paraphraser.paraphrase(
            text,
            max_length=args.max_length,
            num_return_sequences=args.num_paraphrases
        )
        
        if len(paraphrases) == 1:
            print(f"\n✨ Paraphrase:\n{paraphrases[0]}")
        else:
            print(f"\n✨ Paraphrases:")
            for i, paraphrase in enumerate(paraphrases, 1):
                print(f"\n{i}. {paraphrase}")
    
    elif mode == "both" and summarizer and paraphraser:
        print("\n🔄 Summarizing...")
        summary = summarizer.summarize(
            text,
            max_length=args.max_length,
            min_length=args.min_length
        )
        print(f"\n📋 Summary:\n{summary}")
        
        print("\n🔄 Paraphrasing summary...")
        paraphrases = paraphraser.paraphrase(
            summary,
            num_return_sequences=args.num_paraphrases
        )
        
        if len(paraphrases) == 1:
            print(f"\n✨ Paraphrased Summary:\n{paraphrases[0]}")
        else:
            print(f"\n✨ Paraphrased Summaries:")
            for i, paraphrase in enumerate(paraphrases, 1):
                print(f"\n{i}. {paraphrase}")

if __name__ == "__main__":
    main()
