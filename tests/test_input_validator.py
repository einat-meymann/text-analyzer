"""Tests for input validator."""
import pytest
import os
import json
import tempfile
from argparse import Namespace
from input_validator import *

@pytest.fixture
def temp_csv_file():
    """Create a temporary CSV file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
        yield f.name
    os.unlink(f.name)

@pytest.fixture
def temp_json_file():
    """Create a temporary JSON file."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        yield f.name
    os.unlink(f.name)

def test_validate_file_exists(temp_csv_file):
    """Test file existence validation."""
    # Test existing file
    with open(temp_csv_file, 'w') as f:
        f.write("test")
    assert validate_file_exists(temp_csv_file)
    
    # Test non-existent file
    assert not validate_file_exists("nonexistent.csv")

def test_validate_csv_format(temp_csv_file):
    """Test CSV format validation."""
    # Valid CSV
    with open(temp_csv_file, 'w') as f:
        f.write("header1,header2\nvalue1,value2")
    assert validate_csv_format(temp_csv_file, ["header1", "header2"])
    
    # Invalid headers
    assert not validate_csv_format(temp_csv_file, ["wrong", "headers"])
    
    # Empty file
    with open(temp_csv_file, 'w') as f:
        f.write("")
    assert not validate_csv_format(temp_csv_file, ["header"])

def test_validate_sentences_file(temp_csv_file):
    """Test sentences file validation."""
    # Valid sentences file
    with open(temp_csv_file, 'w') as f:
        f.write("sentence\nThis is a test sentence.")
    assert validate_sentences_file(temp_csv_file)
    
    # Invalid header
    with open(temp_csv_file, 'w') as f:
        f.write("wrong_header\nThis is a test sentence.")
    assert not validate_sentences_file(temp_csv_file)

def test_validate_people_file(temp_csv_file):
    """Test people file validation."""
    # Valid people file
    with open(temp_csv_file, 'w') as f:
        f.write("Name,Other Names\nHarry Potter,The Boy Who Lived")
    assert validate_people_file(temp_csv_file)
    
    # Invalid headers
    with open(temp_csv_file, 'w') as f:
        f.write("wrong,headers\nHarry Potter,The Boy Who Lived")
    assert not validate_people_file(temp_csv_file)

def test_validate_remove_words_file(temp_csv_file):
    """Test remove words file validation."""
    # Valid remove words file
    with open(temp_csv_file, 'w') as f:
        f.write("words\nthe\na\nan")
    assert validate_remove_words_file(temp_csv_file)
    
    # Invalid header
    with open(temp_csv_file, 'w') as f:
        f.write("wrong_header\nthe\na\nan")
    assert not validate_remove_words_file(temp_csv_file)

def test_validate_question_number():
    """Test question number validation."""
    valid_numbers = ["1", "2", "3", "4", "5", "6", "7", "8"]
    invalid_numbers = ["0", "9", "a", "", None]
    
    for num in valid_numbers:
        assert validate_question_number(num)
    
    for num in invalid_numbers:
        assert not validate_question_number(num)

def test_validate_json_file(temp_json_file):
    """Test JSON file validation."""
    # Valid JSON with required keys
    data = {"keys": ["value1", "value2"]}
    with open(temp_json_file, 'w') as f:
        json.dump(data, f)
    assert validate_json_file(temp_json_file, ["keys"])
    
    # Missing required key
    assert not validate_json_file(temp_json_file, ["missing_key"])
    
    # Invalid JSON
    with open(temp_json_file, 'w') as f:
        f.write("invalid json")
    assert not validate_json_file(temp_json_file, ["keys"])

def test_validate_files_non_existent():
    """Test files non-existent validation."""
    assert not validate_file_exists("nonexistent.csv")
    assert not validate_file_exists("nonexistent.txt")
    assert not validate_file_exists("nonexistent.json")
    assert not validate_csv_format("nonexistent.csv", ["header"])
    assert not validate_sentences_file("nonexistent.txt")
    assert not validate_people_file("nonexistent.csv")
    assert not validate_remove_words_file("nonexistent.csv")

def test_validate_positive_integer():
    """Test positive integer validation."""
    valid_values = ["1", "42", "100"]
    invalid_values = ["-1", "a", "", None]
    
    for val in valid_values:
        assert validate_positive_integer(val)
    
    for val in invalid_values:
        assert not validate_positive_integer(val)

def test_validate_inputs():
    """Test input validation."""
    # Test valid inputs for each task
    def create_args(task, **kwargs):
        return Namespace(task=task, sentences=None, names=None, removewords=None, **kwargs)
    
    # Task 2
    args = create_args("2", maxk="3")
    assert validate_inputs(args)
    
    # Task 4 with valid JSON
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump({"keys": ["query1"]}, f)
        # Need to flush and close the file before reading it
        f.flush()
        f.close()
        args = create_args("4", qsek_query_path=f.name)
        print(f"args: {args}")
        assert validate_inputs(args)
    os.unlink(f.name)
    
    # Task 6
    args = create_args("6", windowsize="2", threshold="1")
    print(f"args: {args}")
    print(f"validate_inputs(args): {validate_inputs(args)}")
    assert validate_inputs(args)
    
    # Invalid inputs
    invalid_cases = [
        create_args("9"),  # Invalid task
        create_args("2", maxk="-1"),  # Invalid maxk
        create_args("4"),  # Missing query path
        create_args("6", windowsize="-1"),  # Invalid window size
    ]
    
    for args in invalid_cases:
        assert not validate_inputs(args)
