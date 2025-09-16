"""Unit tests for preprocessing functions."""
import pytest
from preprocessing import *
import os
import json
import files_handler

@pytest.fixture
def sample_sentences():
    return [
        "Harry rode on a silver chariot",
        "It shined!    like a star of platinum",
        "He was known as the red magician"
    ]

@pytest.fixture
def remove_words():
    return ["on", "a", "he", "as", "of", "it", "was", "the"]

@pytest.fixture
def expected_cleaned_sentences():
    return [
        "harry rode silver chariot",
        "shined like star platinum",
        "known red magician"
    ]

@pytest.fixture
def preprocessing():
    sentences_filename, people_filename, remove_words_filename = files_handler.create_temp_files()
    return Preprocessing(question_number=1, names_file_path=people_filename, sentences_file_path=sentences_filename, remove_words_file_path=remove_words_filename)

def test_convert_to_lowercase(preprocessing):
    assert preprocessing.convert_to_lowercase("Harry Potter") == "harry potter"
    assert preprocessing.convert_to_lowercase("IT SHINED!") == "it shined!"

def test_remove_punctuation(preprocessing):
    assert preprocessing.remove_punctuation("shined!") == "shined"
    assert preprocessing.remove_punctuation("hello, world!") == "hello world"
    assert preprocessing.remove_punctuation("test.test") == "test test"

def test_remove_unwanted_words(preprocessing):
    text = "harry rode on a silver chariot"
    words_to_remove = ["on", "a", "he", "as", "of", "it", "was", "the"]
    assert preprocessing.remove_unwanted_words(text, words_to_remove) == "harry rode silver chariot"

def test_remove_consecutive_whitespace(preprocessing):
    assert preprocessing.remove_consecutive_whitespace("hello   world") == "hello world"
    assert preprocessing.remove_consecutive_whitespace("test    \t  spaces") == "test spaces"

def test_split_into_words(preprocessing):
    assert preprocessing.split_into_words("hello world test") == ["hello", "world", "test"]
    assert preprocessing.split_into_words("  spaces  around  ") == ["spaces", "around"]

def test_remove_duplicate_names(preprocessing):
    people = [
        [["harry", "potter"], []],
        [["ron", "weasley"], []],
        [["harry", "potter"], []]  # duplicate
    ]
    result = preprocessing.remove_duplicate_names(people)
    assert len(result) == 2
    assert result[0][NAME] == ["harry", "potter"]
    assert result[1][NAME] == ["ron", "weasley"]

def test_full_sentence_cleaning(preprocessing, sample_sentences, remove_words, expected_cleaned_sentences):
    """Test the full cleaning pipeline for sentences."""
    cleaned = []
    for sentence in sample_sentences:
        # Apply all cleaning steps in sequence
        text = preprocessing.convert_to_lowercase(sentence)
        text = preprocessing.remove_punctuation(text)
        text = preprocessing.remove_unwanted_words(text, remove_words)
        text = preprocessing.remove_consecutive_whitespace(text)
        cleaned.append(text)
    
    assert cleaned == expected_cleaned_sentences 

def test_remove_consecutive_whitespace(preprocessing):
    """Test removing empty sentences."""
    sentences = ["", "   ", "This is a sentence."]
    cleaned_sentences = [preprocessing.remove_consecutive_whitespace(sentence) for sentence in sentences]
    assert cleaned_sentences == ["", "", "This is a sentence."]

def test_remove_words_from_sentences(preprocessing):
    """Test removing specific words from sentences."""
    sentences = ["Harry rode on a silver chariot", "It shined like a star of platinum"]
    words_to_remove = ["on", "a", "it"]
    cleaned_sentences = [preprocessing.remove_unwanted_words(sentence, words_to_remove) for sentence in sentences]
    expected = ["Harry rode silver chariot", "shined like star of platinum"]
    assert cleaned_sentences == expected

def test_handle_invalid_file_paths(preprocessing):
    """Test handling of invalid file paths."""
    invalid_preprocessing = Preprocessing(question_number=1, names_file_path="invalid_path.csv", sentences_file_path="invalid_path.txt", remove_words_file_path="REMOVEWORDS.csv")
    with pytest.raises(FileNotFoundError):
        invalid_preprocessing.do_preprocessing()

def test_remove_special_characters(preprocessing):
    """Test removing special characters from sentences."""
    text = "Hello, world! This is a test."
    cleaned_text = preprocessing.remove_punctuation(text)
    assert cleaned_text == "Hello world This is a test"

def test_remove_unwanted_words_with_empty_list(preprocessing):
    """Test removing unwanted words with an empty list."""
    text = "Harry rode on a silver chariot"
    cleaned_text = preprocessing.remove_unwanted_words(text, [])
    assert cleaned_text == text  # No words should be removed

def test_remove_consecutive_whitespace_with_multiple_spaces(preprocessing):
    """Test removing consecutive whitespace."""
    text = "This   is   a   test."
    cleaned_text = preprocessing.remove_consecutive_whitespace(text)
    assert cleaned_text == "This is a test."

def test_split_into_words_with_special_characters(preprocessing):
    """Test splitting sentences into words with special characters."""
    text = "Hello world This is a test"
    words = preprocessing.split_into_words(text)
    assert words == ["Hello", "world", "This", "is", "a", "test"]

def test_full_pipeline(preprocessing):
    """Test the full cleaning pipeline for sentences."""
    sentences = ["Harry rode on a silver chariot", "It shined! like a star of platinum"]
    cleaned = []
    for sentence in sentences:
        text = preprocessing.convert_to_lowercase(sentence)
        text = preprocessing.remove_punctuation(text)
        text = preprocessing.remove_unwanted_words(text, ["on", "of", "a", "it"])
        text = preprocessing.remove_consecutive_whitespace(text)
        cleaned.append(text)
    
    expected_cleaned_sentences = ["harry rode silver chariot", "shined like star platinum"]
    assert cleaned == expected_cleaned_sentences

def test_remove_unwanted_words_empty(preprocessing):
    """Test removing unwanted words from an empty string."""
    text = ""
    words_to_remove = ["on", "a", "he"]
    cleaned_text = preprocessing.remove_unwanted_words(text, words_to_remove)
    assert cleaned_text == ""  # Should remain empty

def test_remove_unwanted_words_no_match(preprocessing):
    """Test removing unwanted words when there are no matches."""
    text = "This is a test sentence."
    words_to_remove = ["not", "in", "the", "list"]
    cleaned_text = preprocessing.remove_unwanted_words(text, words_to_remove)
    assert cleaned_text == text  # Should remain unchanged

def test_remove_punctuation_edge_cases(preprocessing):
    """Test removing punctuation from edge cases."""
    text = "!!!"
    cleaned_text = preprocessing.remove_punctuation(text)
    assert cleaned_text == ""  # Should remove all punctuation

def test_convert_to_lowercase_edge_cases(preprocessing):
    """Test converting to lowercase with edge cases."""
    text = "   "
    cleaned_text = preprocessing.convert_to_lowercase(text)
    assert cleaned_text == "   "  # Should remain unchanged

def test_full_pipeline_with_edge_cases(preprocessing):
    """Test the full cleaning pipeline with edge cases."""
    sentences = ["", "   ", "!!!", "Harry rode on a silver chariot"]
    cleaned = []
    for sentence in sentences:
        text = preprocessing.convert_to_lowercase(sentence)
        text = preprocessing.remove_punctuation(text)
        text = preprocessing.remove_unwanted_words(text, ["on", "a", "it"])
        text = preprocessing.remove_consecutive_whitespace(text)
        cleaned.append(text)
    
    expected_cleaned_sentences = ["", "", "", "harry rode silver chariot"]
    assert cleaned == expected_cleaned_sentences

def test_remove_unwanted_words_with_special_characters(preprocessing):
    """Test removing unwanted words with special characters."""
    text = "Harry rode on a silver chariot!"
    words_to_remove = ["on", "a"]
    cleaned_text = preprocessing.remove_unwanted_words(text, words_to_remove)
    assert cleaned_text == "Harry rode silver chariot!"  # Should remove "on" and "a"

def test_remove_consecutive_whitespace_with_edge_cases(preprocessing):
    """Test removing consecutive whitespace with edge cases."""
    text = "This   is   a   test."
    cleaned_text = preprocessing.remove_consecutive_whitespace(text)
    assert cleaned_text == "This is a test."  # Should remove extra spaces

def test_split_into_words_with_empty_string(preprocessing):
    """Test splitting an empty string into words."""
    text = ""
    words = preprocessing.split_into_words(text)
    assert words == []  # Should return an empty list

def test_remove_special_characters_with_numbers(preprocessing):
    """Test removing special characters from a string with numbers."""
    text = "Hello, world! 1234."
    cleaned_text = preprocessing.remove_punctuation(text)
    assert cleaned_text == "Hello world 1234"  # Should remove punctuation

def test_full_pipeline_with_special_characters(preprocessing):
    """Test the full cleaning pipeline with special characters."""
    sentences = ["Harry rode on a silver chariot!", "It shined! like a star of platinum."]
    cleaned = []
    for sentence in sentences:
        text = preprocessing.convert_to_lowercase(sentence)
        text = preprocessing.remove_punctuation(text)
        text = preprocessing.remove_unwanted_words(text, ["on", "a", "it"])
        text = preprocessing.remove_consecutive_whitespace(text)
        cleaned.append(text)
    
    expected_cleaned_sentences = ["harry rode silver chariot", "shined like star of platinum"]
    assert cleaned == expected_cleaned_sentences

def test_format_to_json(preprocessing):
    """Test formatting data to JSON."""
    expected_output = {
        "Question 1": {
            "Processed Sentences": files_handler.SENTENCES_PREPROCESSED,
            "Processed Names": files_handler.PEOPLE_PREPROCESSED
        }
    }
    output = preprocessing.format_to_json(files_handler.PEOPLE_PREPROCESSED, files_handler.SENTENCES_PREPROCESSED)
    assert output == expected_output

def test_preprocess_sentences(preprocessing):
    """Test preprocessing sentences."""
    preprocessed = preprocessing.preprocess_sentences()
    expected = files_handler.SENTENCES_PREPROCESSED
    assert preprocessed == expected

def test_preprocess_people(preprocessing):
    """Test preprocessing people."""
    preprocessed_people = preprocessing.preprocess_people()
    expected = files_handler.PEOPLE_PREPROCESSED
    assert preprocessed_people == expected

def test_do_preprocessing(preprocessing):
    """Test the full preprocessing pipeline."""
    output = preprocessing.do_preprocessing()
    expected = json.dumps(preprocessing.format_to_json(files_handler.PEOPLE_PREPROCESSED, files_handler.SENTENCES_PREPROCESSED), indent=4)
    assert output == expected
