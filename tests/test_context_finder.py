"""Unit tests for context finder."""
import json
from context_finder import ContextFinder

def test_simple_context():
    """Test finding context with single occurrence."""
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "saw", "snitch"]
    ]
    
    people = [
        [["harry", "potter"], []]
    ]
    
    finder = ContextFinder(question_number=5, sentences=sentences, people=people, n=1)
    finder.create_context_mapping()
    results = finder.format_results()
    expected = json.dumps({"Question 5": {"Person Contexts and K-Seqs": \
        [["harry potter",[["caught"],["harry"],["potter"],["snitch"]]]]}}, indent=4)
    assert results == expected

def test_multiple_contexts():
    """Test finding context for multiple people."""
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["harry", "potter", "caught", "snitch"],
        ["hermione", "granger", "saw", "harry"]
    ]
    
    people = [
        [["harry", "potter"], []],
        [["hermione", "granger"], []]
    ]
    
    finder = ContextFinder(question_number=5, sentences=sentences, people=people, n=1)
    finder.create_context_mapping()
    results = finder.format_results()
    
    expected = json.dumps({"Question 5": {"Person Contexts and K-Seqs": \
        [["harry potter",[["caught"],["granger"],["harry"],["hermione"],\
        ["potter"],["saw"],["snitch"]]],["hermione granger",[["granger"],\
        ["harry"],["hermione"],["saw"]]]]}}, indent=4)
    
    assert results == expected
