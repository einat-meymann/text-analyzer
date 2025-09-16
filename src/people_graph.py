from context_finder import ContextFinder
import json
from typing import List

NAME = 0
OTHER_NAMES = 1

class PeopleGraph:
    """Class for generating a graph of people and their connections."""
    def __init__(self, question_number: int, 
                 people: List[List[List[str]]], 
                 sentences: List[List[str]], 
                 window_size: int, 
                 threshold: int) -> None:
        """Initialize the PeopleGraph class."""
        self.question_number = question_number
        self.people = people
        self.sentences = sentences
        self.window_size = window_size
        self.threshold = threshold
        self.pair_occurences = {}
        self.windows = []

    def create_graph(self) -> dict:
        """Create a graph of people and their connections."""
        graph = {}
        for person1 in self.people:
            full_name1 = self.get_full_name(person1)
            for person2 in self.people:
                full_name2 = self.get_full_name(person2)
                if person1 != person2:
                    pair = tuple(sorted([full_name1, full_name2]))
                    if pair not in graph:
                        graph[pair] = 0
        return graph

    def get_full_name(self, person: List[str]) -> str:
        """Get the full name of a person as a string."""
        return " ".join(person[NAME])

    def get_all_names(self, person: List[str]) -> set:
        """Get all names of a person as a set."""
        return set(person[NAME]) | set(person[OTHER_NAMES][0] if person[OTHER_NAMES] else [])

    def generate_windows(self, sentences: List[List[str]], k: int) -> List[List[str]]:
        """Generate windows of sentences."""
        windows = []
        for i in range(len(sentences) - k + 1):
            window = sentences[i:i + k]
            windows.append(window)
        return windows
    
    def generate_graph(self) -> List[List[str]]:
        """Generate a graph of people and their connections."""
        results = []
        
        # Initialize self.pair_occurences with keys for all pairs of people
        self.pair_occurences = self.create_graph()
        
        # Generate windows of text to go over
        self.windows = self.generate_windows(self.sentences, self.window_size)
        
        # Update self.pair_occurences with counts for each window
        for window in self.windows:
            person_names = self.get_person_name_lookup()
            found_people = self.find_people_in_window(window, person_names)
            self.update_pair_occurrences(found_people)
        
        # Filter out pairs that don't meet the threshold
        for pair in self.pair_occurences:
            if self.pair_occurences[pair] >= self.threshold:
                results.append(pair)
        
        # Format results as requested
        results = [[pair[0].split(), pair[1].split()] for pair in results]
        results.sort()
        
        return results

    def get_person_name_lookup(self) -> dict:
        """Create lookup dictionary mapping full names to all possible names."""
        person_names = {}
        for person in self.people:
            full_name = self.get_full_name(person)
            person_names[full_name] = set(self.get_all_names(person))
        return person_names

    def find_people_in_window(self, window: List[List[str]], person_names: dict) -> set:
        """Find all people mentioned in a window of sentences."""
        found_people = set()  # Use set to avoid duplicates
        for sentence in window:
            sentence_set = set(sentence)
            for full_name, names in person_names.items():
                if names & sentence_set:  # If any name appears in sentence
                    found_people.add(full_name)
        return found_people

    def update_pair_occurrences(self, found_people: set) -> None:
        """Update occurrence counts for all pairs of people."""
        # Convert to list for indexing
        num_found_people = len(found_people)
        found_people_list = list(found_people)
        
        # Make pairs from all people found in window
        for i in range(num_found_people):
            for j in range(i + 1, num_found_people):
                pair = tuple(sorted([found_people_list[i], found_people_list[j]]))
                if pair in self.pair_occurences:
                    self.pair_occurences[pair] += 1

    def format_results(self, results: List[List[str]]) -> str:
        """Format results as JSON string."""
        return json.dumps({
            f"Question {self.question_number}": {
                "Pair Matches": results
            }
        }, indent=4)

    def print_pair_occurrences(self) -> None:
        """Print the graph."""
        print(self.pair_occurences)


if __name__ == "__main__":
    ...




