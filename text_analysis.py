
import re


# Function to extract email IDs
def extract_emails(text):

    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    emails = re.findall(pattern, text)

    return emails


# Function to clean words
def clean_words(text):

    # Remove email IDs before counting words
    text = re.sub(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        '',
        text
    )

    # Convert text into lowercase words
    words = re.findall(r'\b[a-zA-Z0-9]+\b', text.lower())

    return words


# Function to count words
def word_frequency(text):

    words = clean_words(text)

    frequency = {}

    for word in words:

        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


# Function to find unique words
def unique_words(text):

    words = clean_words(text)

    unique = sorted(set(words))

    return unique


# Function to calculate file statistics
def file_statistics(text):

    lines = len(text.splitlines())

    words = clean_words(text)

    word_count = len(words)

    characters = len(text)

    return lines, word_count, characters


# Function to find five most frequent words
def top_five_words(text):

    frequency = word_frequency(text)

    # Sort words according to frequency
    result = sorted(
        frequency.items(),
        key=lambda item: (-item[1], item[0])
    )

    return result[:5]


# Function to search a word
def search_word(text, search):

    frequency = word_frequency(text)

    search = search.lower()

    return frequency.get(search, 0)
