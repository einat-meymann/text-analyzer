"""Unit tests for people graph."""
import json
from people_graph import PeopleGraph

def test_simple_graph():
    """Test basic graph generation."""
    sentences = [
        ["harry", "potter", "and", "hermione", "granger"],
        ["ron", "weasley", "with", "harry", "potter"]
    ]
    
    people = [
        [["harry", "potter"], []],
        [["hermione", "granger"], []],
        [["ron", "weasley"], []]
    ]
    
    graph = PeopleGraph(question_number=6, 
                       people=people, 
                       sentences=sentences,
                       window_size=1,
                       threshold=1)
    result = graph.generate_graph()
    result = graph.format_results(result)
    expected = json.dumps({
        "Question 6": {
            "Pair Matches": [
                [["harry", "potter"], ["hermione", "granger"]],
                [["harry", "potter"], ["ron", "weasley"]]
            ]
        }
    }, indent=4)
    
    print(result)
    print(expected)
    assert result == expected

def test_with_aliases():
    """Test graph generation with aliases."""
    sentences = [
        ["harile", "met", "ronnie"],
        ["harry", "potter", "saw", "ron", "weasley"]
    ]
    
    people = [
        [["harry", "potter"], [["harile"]]],
        [["ron", "weasley"], [["ronnie"]]]
    ]
    
    graph = PeopleGraph(question_number=6, 
                       people=people, 
                       sentences=sentences,
                       window_size=1,
                       threshold=1)
    result = graph.generate_graph()
    result = graph.format_results(result)
    
    expected = json.dumps({
        "Question 6": {
            "Pair Matches": [
                [["harry", "potter"], ["ron", "weasley"]]
            ]
        }
    }, indent=4)
    
    assert result == expected

def test_window_size():
    """Test different window sizes."""
    sentences = [
        ["harry", "potter", "in", "class"],
        ["hermione", "granger", "studied"],
        ["ron", "weasley", "played", "chess"]
    ]
    
    people = [
        [["harry", "potter"], []],
        [["hermione", "granger"], []],
        [["ron", "weasley"], []]
    ]
    
    # Window size 1 - no connections
    graph1 = PeopleGraph(question_number=6, 
                        people=people, 
                        sentences=sentences,
                        window_size=1,
                        threshold=1)
    result1 = graph1.generate_graph()
    result1 = graph1.format_results(result1)
    
    expected1 = json.dumps({
        "Question 6": {
            "Pair Matches": []
        }
    }, indent=4)
    
    assert result1 == expected1
    
    # Window size 2 - connects adjacent sentences
    graph2 = PeopleGraph(question_number=6, 
                        people=people, 
                        sentences=sentences,
                        window_size=2,
                        threshold=1)
    result2 = graph2.generate_graph()
    result2 = graph2.format_results(result2)
    
    expected2 = json.dumps({
        "Question 6": {
            "Pair Matches": [
                [["harry", "potter"], ["hermione", "granger"]],
                [["hermione", "granger"], ["ron", "weasley"]]
            ]
        }
    }, indent=4)
    
    assert result2 == expected2

def test_threshold():
    """Test different thresholds."""
    sentences = [
        ["harry", "potter", "and", "hermione"],
        ["harry", "potter", "with", "hermione"],
        ["harry", "potter", "saw", "ron"]
    ]
    
    people = [
        [["harry", "potter"], []],
        [["hermione", "granger"], [["hermione"]]],
        [["ron", "weasley"], [["ron"]]]
    ]
    
    # Threshold 1 - includes all connections
    graph1 = PeopleGraph(question_number=6, 
                        people=people, 
                        sentences=sentences,
                        window_size=1,
                        threshold=1)
    result1 = graph1.generate_graph()
    result1 = graph1.format_results(result1)
    
    expected1 = json.dumps({
        "Question 6": {
            "Pair Matches": [
                [["harry", "potter"], ["hermione", "granger"]],
                [["harry", "potter"], ["ron", "weasley"]]
            ]
        }
    }, indent=4)
    
    assert result1 == expected1
    
    # Threshold 2 - only includes frequent connections
    graph2 = PeopleGraph(question_number=6, 
                        people=people, 
                        sentences=sentences,
                        window_size=1,
                        threshold=2)
    result2 = graph2.generate_graph()
    result2 = graph2.format_results(result2)
    
    expected2 = json.dumps({
        "Question 6": {
            "Pair Matches": [
                [["harry", "potter"], ["hermione", "granger"]]
            ]
        }
    }, indent=4)
    
    assert result2 == expected2
