from sortedcontainers import SortedSet
import json
from typing import List

NAME = 0
OTHER_NAMES = 1

class ContextFinder:
    def __init__(self, question_number: int, 
                 sentences: List[List[str]], 
                 people: List[List[List[str]]], 
                 n: int) -> None:
        """Initialize the ContextFinder class."""
        self.question_number = question_number
        self.sentences = sentences
        self.people = people
        self.n = n
        self.mapping = {}
    
    def find_sentences_containing_person(self, person: List[List[str]]) -> List[List[str]]:
        """Find sentences containing a person."""
        results = []
        for sentence in self.sentences:
            person_names = person[NAME][:]
            if person[OTHER_NAMES]:
                person_names.extend(person[OTHER_NAMES][0])
            for name in person_names:
                if name in sentence:
                    results.append(sentence)
        return results

    def find_k_seqs(self, sentences: List[List[str]], k: int) -> SortedSet[str]:
        """Find k-sequences of words in sentences."""
        k_seqs = SortedSet()
        for sentence in sentences:
            for seq_length in range(1, k + 1):
                edge = len(sentence) - seq_length
                for i in range(edge + 1):
                    sequence = " ".join(sentence[i:i + seq_length])
                    k_seqs.add(sequence)
        return k_seqs

    def create_context_mapping(self) -> None:
        """Create a mapping of people to their k-sequences."""
        for person in self.people:
            # Find sentences containing the person
            appearances = self.find_sentences_containing_person(person)
            # Find k-sequences in the sentences
            k_seqs = self.find_k_seqs(appearances, self.n)
            # Get the person's name
            name = " ".join(person[NAME])
            # Add the person's name and k-sequences to the mapping
            self.mapping[name] = list(k_seqs)

    def format_results(self) -> str:
        """Format the results into a JSON string."""
        parsed_mapping = []
        for name, seqs in self.mapping.items():
            seqs_parsed = []
            for seq in seqs:
                seqs_parsed.append(seq.split())
            if seqs_parsed:
                parsed_mapping.append([name, seqs_parsed])
        parsed_mapping.sort()
        return json.dumps({
            f"Question {self.question_number}": {
                "Person Contexts and K-Seqs": parsed_mapping
            }
        }, indent=4)


if __name__ == "__main__":
    ...



