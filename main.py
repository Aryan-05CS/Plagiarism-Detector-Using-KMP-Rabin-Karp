from src.file_reader import read_file
from src.preprocess import clean_text
from src.kmp import kmp_search
from src.rabin_karp import rabin_karp_search
from src.similarity import calculate_similarity
from src.report import generate_report
from src.ngram import generate_ngrams

# File Paths
ORIGINAL = "documents/original.txt"
SUBMITTED = "documents/submitted.txt"

# Read Documents
text1 = clean_text(read_file(ORIGINAL))
text2 = clean_text(read_file(SUBMITTED))

# Convert to Word Lists
words1 = text1.split()
words2 = text2.split()

# Generate 3-word phrases (Trigrams)
phrases1 = generate_ngrams(words1, 3)
phrases2 = generate_ngrams(words2, 3)

# Join phrases for pattern searching
search_text = " | ".join(phrases2)

# Detect Matches
matched_phrases = []

for phrase in phrases1:

    kmp_match = kmp_search(search_text, phrase)
    rk_match = rabin_karp_search(search_text, phrase)

    if kmp_match or rk_match:
        matched_phrases.append(phrase)

# Remove duplicates
matched_phrases = list(set(matched_phrases))

# Similarity Calculation
similarity = calculate_similarity(
    phrases1,
    phrases2
)

# Risk Level
if similarity < 30:
    risk = "LOW"
elif similarity < 70:
    risk = "MEDIUM"
else:
    risk = "HIGH"

# Generate Report
generate_report(
    similarity,
    matched_phrases
)

# Dashboard Output
print("\n" + "=" * 50)
print("      PLAGIARISM DETECTION REPORT")
print("=" * 50)

print(f"\nOriginal Words      : {len(words1)}")
print(f"Submitted Words     : {len(words2)}")

print(f"\nOriginal Phrases    : {len(phrases1)}")
print(f"Submitted Phrases   : {len(phrases2)}")

print(f"\nMatched Phrases     : {len(matched_phrases)}")

print(f"\nSimilarity Score    : {similarity:.2f}%")
print(f"Risk Level          : {risk}")

print("\nAlgorithms Used:")
print("✓ KMP String Matching")
print("✓ Rabin-Karp Hashing")
print("✓ N-Gram Phrase Matching")
print("✓ Sliding Window Technique")

print("\nReport Saved To:")
print("outputs/report.txt")

print("=" * 50)

# Display Matched Phrases
print("\nTop Matched Phrases:\n")

for i, phrase in enumerate(matched_phrases[:10], start=1):
    print(f"{i}. {phrase}")

if len(matched_phrases) > 10:
    print(f"\n... and {len(matched_phrases) - 10} more matches")