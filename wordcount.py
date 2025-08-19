
#path:  C:\Users\SANJAY\Downloads\Mini py projects

# Count total words, characters (with and without spaces), lines, and paragraphs
# Find the most frequent words (top 10) and their frequencies

#Find frequent words
#identify unique words and total vocabulary size
#Find longest and shortest words
#Find words that appear only once (hapax legomena)
# Search for specific words or patterns



#Test Cases
# • Empty file
#     • File with only special characters
#     • Very large file (performance test)
#     • File with mixed languages
#     • Non-existent filepath


"""
2. Word Count Tool
Problem Statement: Develop a comprehensive word counting and text analysis tool that processes text files and provides detailed statistics.
Requirements:
    • Accept a text file path as input
    • Count total words, characters (with and without spaces), lines, and paragraphs
    • Find the most frequent words (top 10) and their frequencies
    • Calculate average words per sentence and characters per word
    • Identify unique words and total vocabulary size
    • Find longest and shortest words
    • Display results in a formatted table
    • Save results to a summary file
    • Handle multiple file formats (.txt, .md, .py, .html)
    • Case-insensitive counting with option for case-sensitive mode
Additional Features:
    • Exclude common stop words (the, and, or, etc.) from frequency analysis
    • Find words that appear only once (hapax legomena)
    • Calculate reading time estimate (average 200 words per minute)
    • Generate word cloud data (word: frequency pairs)
    • Search for specific words or patterns
Bonus Points:
    • Process multiple files at once
    • Compare statistics between different files
    • Export results to CSV format
    • Add command-line interface with options
Test Cases:
    • Empty file
    • File with only special characters
    • Very large file (performance test)
    • File with mixed languages
    • Non-existent file path
"""



import os
import re
from collections import Counter
# Text Analysis Functions

def read_file(file_path):
    """Reads the file and returns its content as text"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(" File not found!")
        return ""


def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()


def get_statistics(text, case_sensitive=False, stopwords=None):
    if not text:
        return {}

    # Handle case
    if not case_sensitive:
        text = text.lower()

    # Basic counts
    chars_with_spaces = len(text)
    chars_without_spaces = len(text.replace(" ", ""))
    lines = text.split("\n")
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    words = re.findall(r'\b\w+\b', text)

    # Remove stopwords if given
    if stopwords:
        words = [w for w in words if w not in stopwords]

    total_words = len(words)
    sentences = re.split(r'[.!?]', text)
    sentences = [s for s in sentences if s.strip()]

    # Frequency analysis
    word_freq = Counter(words)
    most_common = word_freq.most_common(10)
    hapax = [w for w, c in word_freq.items() if c == 1]

    # Vocabulary size
    vocab_size = len(set(words))

    # Longest and shortest words
    longest = max(words, key=len) if words else ""
    shortest = min(words, key=len) if words else ""

    # Reading time
    reading_time = round(total_words / 200, 2)

    #storing in a dict
    stats = {
        "Total Words in the file": total_words,
        "Characters (with spaces)": chars_with_spaces,
        "Characters (without spaces)": chars_without_spaces,
        "Total Lines ": len(lines),
        "Total Paragraphs": len(paragraphs),
        "Most Frequent Words": most_common,
        "Average Words per Sentence": round(total_words / len(sentences), 2) if sentences else 0,
        "Average Characters per Word": round(chars_without_spaces / total_words, 2) if total_words else 0,
        "Unique Words": len(set(words)),
        "Vocabulary Size": vocab_size,
        "Longest Word": longest,
        "Shortest"
        " Word": shortest,
        "Hapax Legomena": hapax[:5],
        "Estimated Reading Time ": reading_time,
    }

    return stats

def print_results(stats):
    print("\nAnalysis Results")
    print("=" * 50)
    for k, v in stats.items():
        if isinstance(v, list):
            v = ", ".join([str(x) for x in v])
        elif isinstance(v, tuple):
            v = ", ".join([str(x) for x in v])
        print(f"{k:20} : {v}")
    print("=" * 50)


def save_summary(stats, output_file="summary.txt"):
     with open(output_file, "w", encoding="utf-8") as f:
         f.write("--- Analysis Results ---\n")
         f.write("=" * 50 + "\n")
         for k, v in stats.items():
             if isinstance(v, list):
                 v = ", ".join([str(x) for x in v])
             elif isinstance(v, tuple):
                 v = ", ".join([str(x) for x in v])
             f.write(f"{k:<30} : {v}\n")
         f.write("=" * 50 + "\n")
     print(f"\nResults saved to {output_file}")

# Main Program
if __name__ == "__main__":
    file_path = input("Enter the path of the text file: ").strip()
    supported_formats = (".txt", ".md", ".py", ".html")

    if not file_path.lower().endswith(supported_formats):
        print("Unsupported file type. Only .txt, .md, .py, .html are supported.")
        exit()

    text = read_file(file_path)
    text = clean_text(text)
    stopwords = {"the", "and", "or", "is", "to", "a", "of", "in", "that", "it"}

    choice = input("Case-sensitive analysis? (y/n): ").lower()
    case_sensitive = True if choice == "y" else False

    stats = get_statistics(text, case_sensitive= case_sensitive, stopwords=stopwords)
    print_results(stats)
    
    save_summary()
