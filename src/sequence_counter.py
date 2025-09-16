from typing import Dict, List
import json


class SequenceCounter:
    def __init__(self, question_number: int, sentences: List[List[str]], n: int) -> None:
        """Initialize the SequenceCounter class."""
        self.question_number: int = question_number
        self.sentences: List[List[str]] = sentences
        self.n: int = n
        self.sequence_counts: Dict[str, Dict[str, int]] = {}

    def count_sequences(self) -> None:
        """Count sequences of words from 1 to n in all sentences."""
        for k in range(1, self.n + 1):
            self.sequence_counts[f"{k}_seq"] = {}
        
        # Iterate through each sentence in the input sentences
        for sentence in self.sentences:
            # For each sequence length k from 1 to n
            for seq_length in range(1, self.n + 1):
                # Calculate how far we can slide the window of size k
                edge = len(sentence) - seq_length
                # Slide window of size k across the sentence
                for start in range(edge + 1):
                    # Join words in current window into a sequence
                    sequence = " ".join(sentence[start:start + seq_length])
                    # Get current count for this sequence, defaulting to 0 if not seen before
                    if sequence in self.sequence_counts[f"{seq_length}_seq"]:
                        current_count = self.sequence_counts[f"{seq_length}_seq"][sequence]
                    else:
                        current_count = 0
                    # Add 1 count for this sequence
                    self.sequence_counts[f"{seq_length}_seq"][sequence] = current_count + 1

    def get_sequence_counts(self) -> Dict[str, Dict[str, int]]:
        """Get sequence counts."""
        return self.sequence_counts

    def format_results(self) -> str:
        """Format results as specified in the example."""
        results = []
        for k in range(1, self.n + 1):
            key = f"{k}_seq"
            counts = []
            for sequence, count in self.sequence_counts[key].items():
                counts.append([sequence, count])
            counts.sort()  # Sort alphabetically
            results.append([key, counts])
        
        return json.dumps({
            f"Question {self.question_number}": {
                f"{self.n}-Seq Counts": results
            }
        }, indent=4)

if __name__ == "__main__":
    ...