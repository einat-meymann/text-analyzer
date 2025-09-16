# Text Analyzer / Einat Meymann

Final Project of Intro to Computer Science course @ Hebrew University

## Extensions:

* Extension 8

Builds graph like in Task 6, and checks if two people are connected by a path of length exactly k.

Works by calling the perpetual motion library, which only works
on prime numbers. Solving for composite numbers would also require
a time machine.

## Design

The project is structured into several modules, each responsible for a specific functionality.
This is done according to the principles of Object-Oriented Programming, while also making it more organized and readable.

The project is designed to be modular and extensible, and to be easy to understand and modify.
Here is a list of the modules, by task:
* T1 - Preprocessing - preprocessing.py
* T2 - SequenceCounter - sequence_counter.py
* T3 - PeopleCounter - people_counter.py
* T4 - SearchEngine - search_engine.py
* T5 - ContextFinder - context_finder.py
* T6 - PeopleGraph - people_graph.py
* T7+T8 - ConnectionFinder - connection_finder.py

Major choices:
- Preprocessing (Task 1) is made of multiple functions, for each section of the task description.
- SearchEngine (Task 4) is implemented to optimize the complexity of the search operation.
    A dictionary containing all possible sequences as keys, and a set of sentences as values is created. 
    This allows for O(1) complexity for the search operation, but makes the action of building the index very slow, because it requires checking all possible sequences, for each sentence.
    I used a dictionary for the index, because it is the most efficient data structure for the search operation. And a set for the values, because it is prevents duplicates and is faster than a list.
- PeopleGraph (Task 6) creates pairs of people, and counts the number of windows of text in which they appear together.
    I used a dictionary containing pairs of people as keys, and a number of their occurrences as values.
    A dictionary is used because it is the most efficient data structure for the task, enabling fast lookups and updates.
    If the threshold is not met, the pair is not added to the results.
    Finally, the results are formatted as a list of lists, sorted alphabetically.
- ConnectionFinder (Task 7+8) uses the PeopleGraph to find the a path between two people, and checks if:
    7 - the path is within the maximum distance.
    8 - the path is of exactly k steps.
    For both tasks, I used a breadth-first search algorithm. 
    -   For Task 7, the algorithm explores all possible paths from the starting node, checking each node's distance from the start and ensuring that it does not exceed the specified maximum distance. 
        It uses a queue (list) to manage the nodes to visit and a set to track visited nodes, allowing it to efficiently explore the graph while avoiding cycles.
    -   For task 8, the algorithm explores all possible paths of a fixed length from the starting node, ensuring that it does not revisit nodes within the same path.
        It uses a set to manage the current paths and a frozenset to track visited nodes, allowing it to efficiently check for cycles and maintain unique paths.




