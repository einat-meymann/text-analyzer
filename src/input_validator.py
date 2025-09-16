"""Input validation for text analysis project."""
import os
import csv
from typing import List, Optional, Dict, Any
import json
import argparse

def validate_file_exists(file_path: str) -> bool:
    """Check if file exists and is readable."""
    return os.path.isfile(file_path) and os.access(file_path, os.R_OK)

def validate_csv_format(file_path: str, expected_headers: List[str]) -> bool:
    """Validate CSV file format and headers."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            headers = next(reader, None)
            if not headers or headers != expected_headers:
                return False
            return True
    except Exception:
        return False

def validate_sentences_file(file_path: str) -> bool:
    """Validate sentences CSV file format."""
    if not validate_file_exists(file_path):
        return False
    return validate_csv_format(file_path, ["sentence"])

def validate_people_file(file_path: str) -> bool:
    """Validate people CSV file format."""
    if not validate_file_exists(file_path):
        return False
    return validate_csv_format(file_path, ["Name", "Other Names"])

def validate_remove_words_file(file_path: str) -> bool:
    """Validate remove words CSV file format."""
    if not validate_file_exists(file_path):
        return False
    return validate_csv_format(file_path, ["words"])

def validate_question_number(question_number: str) -> bool:
    """Validate question number."""
    valid_questions = {"1", "2", "3", "4", "5", "6", "7", "8"}
    return question_number in valid_questions

def validate_json_file(file_path: str, required_keys: List[str]) -> bool:
    """Validate JSON file format and required keys."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return all(key in data for key in required_keys)
    except Exception:
        return False

def validate_positive_integer(value: Optional[str]) -> bool:
    """Validate that a value is a positive integer."""
    if not value and value != 0:
        return False
    try:
        num = int(value)
        return num >= 0
    except ValueError:
        return False

def validate_inputs(args: argparse.Namespace) -> bool:
    """Validate all input arguments."""
    # Validate question number
    if not validate_question_number(args.task):
        return False
    # Validate base files if provided
    if args.sentences and not validate_sentences_file(args.sentences):
        return False
    if args.names and not validate_people_file(args.names):
        return False
    if args.removewords and not validate_remove_words_file(args.removewords):
        return False
        
    # Question-specific validations
    if args.task == "2":
        if not validate_positive_integer(args.maxk):
            return False    
    
    elif args.task == "4":
        if not hasattr(args, 'qsek_query_path') or not args.qsek_query_path or not validate_json_file(args.qsek_query_path, ["keys"]):
            return False

    elif args.task == "5":
        if not validate_positive_integer(args.maxk):
            return False

    elif args.task in ("6", "7", "8"):
        if not validate_positive_integer(args.windowsize):
            return False
        if not validate_positive_integer(args.threshold):
            return False
        if args.task in ("7", "8"):
            if not hasattr(args, 'pairs') or not args.pairs or not validate_json_file(args.pairs, ["keys"]):
                return False
            if args.task == "7" and not validate_positive_integer(args.maximal_distance):
                return False
            if args.task == "8" and not validate_positive_integer(args.fixed_length):
                return False
    return True

def print_invalid_input() -> None:
    """Print invalid input message."""
    print("invalid input") 