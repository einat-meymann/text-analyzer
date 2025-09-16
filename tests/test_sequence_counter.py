"""Unit tests for sequence counter."""
import pytest
import json
from sequence_counter import SequenceCounter

sample_sentences = [
        ["harry", "caught", "snitch"],
        ["snitch", "flew", "away"],
        ["hermione", "snitch"]
    ]

expected_output = {
        "Question 2": {
            "3-Seq Counts": [
                ["1_seq", [
                    ["away", 1],
                    ["caught", 1],
                    ["flew", 1],
                    ["harry", 1],
                    ["hermione", 1],
                    ["snitch", 3]
                ]],
                ["2_seq", [
                    ["caught snitch", 1],
                    ["flew away", 1],
                    ["harry caught", 1],
                    ["hermione snitch", 1],
                    ["snitch flew", 1]
                ]],
                ["3_seq", [
                    ["harry caught snitch", 1],
                    ["snitch flew away", 1]
                ]]
            ]
        }
    }

def test_sequence_counting():
    """Test sequence counting with example from instructions."""
    counter = SequenceCounter(question_number=2, sentences=sample_sentences, n=3)
    counter.count_sequences()
    result = json.loads(counter.format_results())
    print(result)
    assert result == expected_output

def test_individual_sequence_counts():
    """Test individual sequence counts."""
    counter = SequenceCounter(question_number=2, sentences=sample_sentences, n=3)
    counter.count_sequences()
    counts = counter.get_sequence_counts()
    
    # Test 1-seq counts
    assert counts["1_seq"]["snitch"] == 3
    assert counts["1_seq"]["harry"] == 1
    assert counts["1_seq"]["away"] == 1
    
    # Test 2-seq counts
    assert counts["2_seq"]["harry caught"] == 1
    assert counts["2_seq"]["caught snitch"] == 1
    assert counts["2_seq"]["snitch flew"] == 1
    
    # Test 3-seq counts
    assert counts["3_seq"]["harry caught snitch"] == 1
    assert counts["3_seq"]["snitch flew away"] == 1

def test_empty_sentences():
    """Test with empty input."""
    counter = SequenceCounter(question_number=2, sentences=[], n=3)
    counter.count_sequences()
    counts = counter.get_sequence_counts()
    assert all(len(counts[f"{k}_seq"]) == 0 for k in range(1, 4))

def test_single_word_sentence():
    """Test with a single-word sentence."""
    counter = SequenceCounter(question_number=2, sentences=[["hello"]], n=3)
    counter.count_sequences()
    counts = counter.get_sequence_counts()
    assert counts["1_seq"]["hello"] == 1
    assert len(counts["2_seq"]) == 0
    assert len(counts["3_seq"]) == 0
