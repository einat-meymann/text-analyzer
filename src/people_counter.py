import json
from typing import List, Union

NAME = 0
OTHER_NAMES = 1

Person = List[Union[List[str], List[List[str]]]]

class PeopleCounter:
    def __init__(self, question_number: int, sentences: List[List[str]], people: List[Person]) -> None:
        """Initialize the PeopleCounter class."""
        self.question_number = question_number
        self.sentences = sentences
        self.people = people
        self.name_counts: dict[str, int] = {}

    def get_full_name(self, person: List[str]) -> str:
        """Get the full name of a person as a string."""
        return " ".join(person[NAME])

    def count_partial_name_matches(self, full_name_parts: List[str], sentence: List[str]) -> int:
        """Count occurrences of partial name matches in sentence."""
        count = 0
        for name_part in full_name_parts:
            count += sentence.count(name_part)
        return count

    def count_other_names(self, other_names: List[List[str]], sentence: List[str]) -> int:
        """Count occurrences of other names in sentence."""
        count = 0
        if other_names:
            for other_name in other_names[0]:
                count += sentence.count(other_name)
        return count

    def count_by_person(self, person: Person, sentence: List[str]) -> int:
        """Count all mentions of a person in a sentence."""
        count: int = 0
        # Count partial name matches. E.g. "Harry", "Potter"
        count += self.count_partial_name_matches(person[NAME], sentence)
        # Count other names. E.g. "The Chosen One"
        count += self.count_other_names(person[OTHER_NAMES], sentence)
        return count

    def count_mentions(self) -> None:
        """Count mentions of each person across all sentences."""
        # If there are no sentences or people, return
        if not self.sentences or not self.people:
            return
        
        # Initialize the count for each person
        for person in self.people:
            self.name_counts[self.get_full_name(person)] = 0
            
        for sentence in self.sentences:
            for person in self.people:
                # Get the full name of the person
                full_name = self.get_full_name(person)
                # Count mentions of the person in the sentence
                self.name_counts[full_name] \
                    += self.count_by_person(person, sentence)

    def format_results(self) -> str:
        """Format results as specified in the example."""
        mentions = [[name, count] for name, count in self.name_counts.items() if count > 0]
        mentions.sort()
        
        return json.dumps({
            f"Question {self.question_number}": {
                "Name Mentions": mentions
            }
        }, indent=4)

if __name__ == "__main__":
    ...