"""Unit tests for connection finder."""
from connection_finder import ConnectionFinder
from people_graph import PeopleGraph

def test_check_connections():
    sentences = [
        ["harry", "potter", "caught", "snitch"],
        ["snitch", "flew", "away", "harry", "potter", 'alpacino'],
        ["hermione", "saw", "snitch", "harry", "potter"]
    ]
    
    people = [
        [["harry", "potter"], [["harile", "harichka"]]],
        [["hermione", "granger"], []],
        [["ron", "weasley"], [["ron", "ronnie", "ronny"]]],
        [['alpaca'], [['alpacino']]]
    ]
    
    # First create graph
    pg = PeopleGraph(question_number=6, people=people, sentences=sentences, window_size=1, threshold=1)
    graph_data = pg.generate_graph()
    print(f"graph_data: {graph_data}")

    # Then find connections
    pairs_to_check = [
        ["harry potter", "hermione granger"],
        ["harry potter", "ron weasley"],
        ["hermione granger", "ron weasley"],
        ["hermione granger", "alpaca"]
    ]
    
    expected_results_exact = {1: [['alpaca', 'hermione granger', False], ['harry potter', 'hermione granger', True], ['harry potter', 'ron weasley', False], ['hermione granger', 'ron weasley', False]],
                    2: [['alpaca', 'hermione granger', True], ['harry potter', 'hermione granger', False], ['harry potter', 'ron weasley', False], ['hermione granger', 'ron weasley', False]],
                    4: [['alpaca', 'hermione granger', False], ['harry potter', 'hermione granger', False], ['harry potter', 'ron weasley', False], ['hermione granger', 'ron weasley', False]]}
    expected_results_max_distance = {1: [['alpaca', 'hermione granger', False], ['harry potter', 'hermione granger', True], ['harry potter', 'ron weasley', False], ['hermione granger', 'ron weasley', False]],
                    2: [['alpaca', 'hermione granger', True], ['harry potter', 'hermione granger', True], ['harry potter', 'ron weasley', False], ['hermione granger', 'ron weasley', False]],
                    4: [['alpaca', 'hermione granger', True], ['harry potter', 'hermione granger', True], ['harry potter', 'ron weasley', False], ['hermione granger', 'ron weasley', False]]}

    for pl in (1,2,4):
        finder = ConnectionFinder(question_number=8, graph_data=graph_data, path_length=pl)
        results = finder.check_connections(pairs_to_check, is_exact=True)
        assert results == expected_results_exact[pl]

        finder = ConnectionFinder(question_number=7, graph_data=graph_data, path_length=pl)
        results = finder.check_connections(pairs_to_check, is_exact=False)
        assert results == expected_results_max_distance[pl]

def test_simple_graph():
    """Test basic graph with direct connections."""
    graph_data = [
        [['a'], ['b']],
        [['b'], ['c']],
        [['c'], ['d']]
    ]
    
    finder = ConnectionFinder(question_number=7, graph_data=graph_data, path_length=2)
    
    # Test exact path length
    pairs = [['a', 'c'], ['a', 'd'], ['b', 'd']]
    results = finder.check_connections(pairs, is_exact=True)
    assert results == [
        ['a', 'c', True],
        ['a', 'd', False],
        ['b', 'd', True]
    ]
    
    # Test max distance
    results = finder.check_connections(pairs, is_exact=False)
    assert results == [
        ['a', 'c', True],   # Can reach within 2 steps
        ['a', 'd', False],  # Takes 3 steps
        ['b', 'd', True]   # Can reach within 2 steps
    ]

def test_cyclic_graph():
    """Test graph with cycles."""
    graph_data = [
        [['a'], ['b']],
        [['b'], ['c']],
        [['c'], ['a']]
    ]
    
    finder = ConnectionFinder(question_number=7, graph_data=graph_data, path_length=3)
    
    pairs = [['a', 'a'], ['a', 'b'], ['a', 'c']]
    results = finder.check_connections(pairs, is_exact=True)
    assert results == [
        ['a', 'a', False],   # a->b->c->a is length 3
        ['a', 'b', False],  # No path of exactly length 3
        ['a', 'c', False]  # No path of exactly length 3
    ]

def test_disconnected_graph():
    """Test graph with disconnected components."""
    graph_data = [
        [['a'], ['b']],
        [['c'], ['d']]
    ]
    
    finder = ConnectionFinder(question_number=7, graph_data=graph_data, path_length=1)
    
    pairs = [['a', 'b'], ['a', 'c'], ['c', 'd']]
    results = finder.check_connections(pairs, is_exact=True)
    assert results == [
        ['a', 'b', True],   # Direct connection
        ['a', 'c', False],  # No path exists
        ['c', 'd', True]   # Direct connection
    ]

def test_empty_graph():
    """Test empty graph."""
    finder = ConnectionFinder(question_number=7, graph_data=[], path_length=1)
    
    pairs = [['a', 'b']]
    results = finder.check_connections(pairs, is_exact=True)
    assert results == [['a', 'b', False]]

def test_path_length_zero():
    """Test path length of zero."""
    graph_data = [[['a'], ['b']]]
    finder = ConnectionFinder(question_number=7, graph_data=graph_data, path_length=0)
    
    pairs = [['a', 'a'], ['a', 'b']]
    results = finder.check_connections(pairs, is_exact=True)
    assert results == [
        ['a', 'a', True],   # Same node, length 0
        ['a', 'b', False]  # Different nodes, can't have length 0
    ]
