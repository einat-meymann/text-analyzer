"""Unit tests for Search Engine."""
import pytest
import json
import os
from search_engine import SearchEngine
import files_handler

def test_empty_queries():
    """Test the search engine with empty queries."""
    engine = SearchEngine(question_number=4)
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    engine.build_index(sentences)
    results = engine.search([])
    assert results == {}

def test_non_existent_queries():
    """Test the search engine with queries that do not exist."""
    engine = SearchEngine(question_number=4)
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    engine.build_index(sentences)
    results = engine.search(["ron weasley", "magic wand"])
    assert results == {
        "ron weasley": [],
        "magic wand": []
    }

def test_build_index_with_no_sentences():
    """Test building index with no sentences."""
    engine = SearchEngine(question_number=4)
    engine.build_index(sentences=[])
    assert engine.sequence_to_sentences == {}

def test_load_kseq_query_file_invalid_format():
    """Test loading kseq query file with invalid format."""
    invalid_query_file = "invalid_query.json"
    with open(invalid_query_file, "w") as f:
        f.write("{ invalid json }")  # Invalid JSON format

    engine = SearchEngine(question_number=4)
    with pytest.raises(json.JSONDecodeError):
        engine.load_kseq_query_file(invalid_query_file)

    os.remove(invalid_query_file)  # Clean up

def test_valid_queries():
    """Test the search engine with valid queries."""
    engine = SearchEngine(question_number=4)
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    engine.build_index(sentences)
    results = engine.search(["snitch", "harry potter"])
    assert results["snitch"] == [["harry", "potter", "caught", "snitch"], ["hermione", "saw", "snitch"], ["snitch", "flew", "away"]]
    assert results["harry potter"] == [["harry", "potter", "caught", "snitch"]]

def test_formatting_results():
    """Test formatting results from the search engine."""
    engine = SearchEngine(question_number=4)
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    engine.build_index(sentences)
    results = engine.search(["snitch"])
    formatted_results = engine.format_results(results)
    expected = json.dumps({
        "Question 4": {
            "K-Seq Matches": [["snitch", [["harry", "potter", "caught", "snitch"], ["hermione", "saw", "snitch"], ["snitch", "flew", "away"]]]]
        }
    }, indent=4)
    assert formatted_results == expected

def test_duplicate_sentences():
    """Test handling of duplicate sentences."""
    engine = SearchEngine(question_number=4)
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["harry", "potter", "caught", "snitch"],  # Duplicate
        ["hermione", "saw", "snitch"]
    ]
    engine.build_index(sentences)
    results = engine.search(["snitch"])
    assert len(results["snitch"]) == 2  # Should return both instances

def test_kseq_query_file():
    kseq_query_file_path = files_handler.get_kseq_query_filename()
    engine = SearchEngine(question_number=4)
    queries = engine.load_kseq_query_file(kseq_query_file_path)
    assert queries == ['breeze ruffled', 'small hand closed', 'dumbledore finally', 'dumbledore', 'well go join celebrations', 'hagrid muffled voice']

def test_simple_search():
    """Test basic search functionality."""
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    
    engine = SearchEngine(question_number=4)
    engine.build_index(sentences)
    
    # Search for single word
    results = engine.search(["snitch"])
    results = engine.format_results(results)
    expected = json.dumps({"Question 4": {"K-Seq Matches": [["snitch",[["harry","potter","caught","snitch"],["hermione","saw","snitch"],["snitch","flew","away"]]]]}}, indent=4)
    assert results == expected

def test_multiple_queries():
    """Test searching for multiple sequences."""
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    
    engine = SearchEngine(question_number=4)
    engine.build_index(sentences)
    
    # Search for two words
    expected = json.dumps({"Question 4": {"K-Seq Matches": [["harry",[["harry","potter","caught","snitch"]]],["potter",[["harry","potter","caught","snitch"]]]]}}, indent=4)
    results = engine.search(["harry", "potter"])
    results = engine.format_results(results)
    assert results == expected

def test_no_matches():
    """Test when queries have no matches."""
    sentences = [
        ["harry", "potter", "magic"],
        ["hermione", "magic", "wand"]
    ]
    
    engine = SearchEngine(question_number=4)
    engine.build_index(sentences)
    
    results = engine.search(["ron", "weasley"])
    results = engine.format_results(results)
    assert results == json.dumps({"Question 4": {"K-Seq Matches": []}}, indent=4)

def test_load_queries():
    """Test loading queries from file."""
    query_file = "test_queries.json"
    with open(query_file, "w") as f:
        json.dump({
            "keys": [
                ["harry", "potter"],
                ["magic", "wand"]
            ]
        }, f)
    
    engine = SearchEngine(question_number=4)
    queries = engine.load_kseq_query_file(query_file)
    expected = [
        "harry potter",
        "magic wand"
    ]
    assert queries == expected
    
    os.remove(query_file)  # Clean up
