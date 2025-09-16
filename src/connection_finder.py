import json
from typing import List, Dict, Set
from people_graph import PeopleGraph

class ConnectionFinder:
    def __init__(self, question_number: int, graph_data: List[List[str]], path_length: int) -> None:
        """Initialize connection finder with graph data and parameters."""
        self.question_number = question_number
        self.path_length = path_length
        self.neighbors = self.build_graph(graph_data) if graph_data else {}
    
    def build_graph(self, graph_data: List[List[str]]) -> Dict[str, Set[str]]:
        """Make a graph from pairs of connected people."""
        neighbors = {}
        for pair in graph_data:
            person1 = " ".join(pair[0])
            person2 = " ".join(pair[1])
            
            if person1 not in neighbors:
                neighbors[person1] = set()
            if person2 not in neighbors:
                neighbors[person2] = set()
                
            neighbors[person1].add(person2)
            neighbors[person2].add(person1)
            
        return neighbors
    
    def find_path_max_distance(self, start: str, end: str, max_distance: int) -> bool:
        """See if two people are connected within max_distance steps."""
        if start not in self.neighbors or end not in self.neighbors:
            return False
            
        to_visit = [(start, 0)]
        visited = {start}
        
        while to_visit:  # While there are still people to check
            person, dist = to_visit.pop(0)  # Get next person to check
            
            if dist > max_distance:
                continue
                
            if person == end:
                return True
                
            # Add unvisited friends to check later
            for neighbor in self.neighbors[person]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    to_visit.append((neighbor, dist + 1))
                    
        return False

    def find_path_of_fixed_length(self, start: str, end: str, fixed_length: int) -> bool:
        """Find if there's a path of exactly fixed_length steps between start and end."""
        if start not in self.neighbors or end not in self.neighbors:
            return False
        
        # Current paths: (person, set of visited people)
        current_paths = {(start, frozenset([start]))}
        # For each step
        for step in range(fixed_length):
            next_paths = set()
            
            # Extend each current path
            for person, visited in current_paths:
                # Try each unvisited neighbor
                for neighbor in self.neighbors[person]:
                    if neighbor not in visited:
                        visited_set = visited | {neighbor}
                        next_paths.add((neighbor, visited_set))
            current_paths = next_paths
        
        # Check if any path ends at the target person
        for person, visited_set in current_paths:
            if person == end:
                return True
        return False

    def check_connections(self, pairs_to_check: List[List[str]], is_exact: bool = False) -> List[List[str]]:
        """Check if each pair of people is connected."""
        results = []
        seen_pairs = set()
        
        for pair in pairs_to_check:
            name1 = pair[0]
            name2 = pair[1]
            
            if name1 > name2:
                name1, name2 = name2, name1
            
            seen_pairs.add((name1, name2))
            
            if is_exact:
                is_connected = self.find_path_of_fixed_length(name1, name2, self.path_length)
            else:
                is_connected = self.find_path_max_distance(name1, name2, self.path_length)
            results.append([name1, name2, is_connected])
        
        results.sort()
        return results
    
    def format_results(self, results: List[List[str]]) -> str:
        """Format results as specified."""
        return json.dumps({
            f"Question {self.question_number}": {
                "Pair Matches": results
            }
        }, indent=4)


if __name__ == "__main__":
    ...