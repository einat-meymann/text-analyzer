"""Unit tests for people counter."""
import pytest
import json
from people_counter import PeopleCounter

def test_simple_counting():
    """Test counting mentions of a single person."""
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["harry", "potter", "saw", "snitch"]
    ]
    
    people = [
        [["harry", "potter"], []]
    ]
    
    counter = PeopleCounter(question_number=3, sentences=sentences, people=people)
    counter.count_mentions()
    result = counter.format_results()
    
    expected = json.dumps({
        "Question 3": {
            "Name Mentions": [
                ["harry potter", 4]
            ]
        }
    }, indent=4)
    
    assert result == expected

def test_multiple_people():
    """Test counting mentions of multiple people with aliases."""
    sentences = [
        ["harry", "potter", "met", "ron"],
        ["harile", "saw", "ronnie"],
        ["harry", "potter", "and", "ron", "weasley"]
    ]
    
    people = [
        [["harry", "potter"], [["harile"]]],
        [["ron", "weasley"], [["ronnie"]]]
    ]
    
    counter = PeopleCounter(question_number=3, sentences=sentences, people=people)
    counter.count_mentions()
    result = counter.format_results()
    print(result)
    expected = json.dumps({
        "Question 3": {
            "Name Mentions": [
                ["harry potter", 5],
                ["ron weasley", 4]
            ]
        }
    }, indent=4)
    
    assert result == expected

def test_no_matches():
    """Test when no people appear in sentences."""
    sentences = [
        ["the", "cat", "sat"],
        ["on", "the", "mat"]
    ]
    
    people = [
        [["harry", "potter"], []],
        [["ron", "weasley"], []]
    ]
    
    counter = PeopleCounter(question_number=3, sentences=sentences, people=people)
    counter.count_mentions()
    result = counter.format_results()
    
    expected = json.dumps({
        "Question 3": {
            "Name Mentions": []
        }
    }, indent=4)
    
    assert result == expected
