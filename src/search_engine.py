from typing import Dict, List, Set, TypeAlias, Tuple
import json

Sentence: TypeAlias = List[str]

class SearchEngine:
    def __init__(self, question_number: int) -> None:
        """Initialize search engine with question number."""
        self.question_number: int = question_number
        self.sequence_to_sentences: Dict[str, Set[Tuple[str]]] = {}
    
    def load_kseq_query_file(self, kseq_query_file_path: str) -> List[str]:
        """Load kseq query file."""
        queries: List[str] = []
        with open(kseq_query_file_path, "r") as file:
            data = json.load(file)
        data = data["keys"]
        for query in data:
            queries.append(" ".join(query))
        return queries

    def run_engine(self, sentences: List[Sentence], queries: List[str]) -> str:
        """Do search."""
        self.build_index(sentences)
        results = self.search(queries)
        return self.format_results(results)

    def build_index(self, sentences: List[Sentence]) -> None:
        """Build index mapping sequences to sentences."""
        for sentence in sentences:
            sentence_tuple = tuple(sentence)
            
            for seq_length in range(1, len(sentence) + 1):
                for start in range(len(sentence) - seq_length + 1):
                    sequence = " ".join(sentence[start:start + seq_length])
                    
                    if sequence not in self.sequence_to_sentences:
                        self.sequence_to_sentences[sequence] = set()
                    self.sequence_to_sentences[sequence].add(sentence_tuple)

        for key in self.sequence_to_sentences:
            self.sequence_to_sentences[key] = sorted(list(self.sequence_to_sentences[key]))

    def search(self, queries: List[str]) -> Dict[str, List[List[str]]]:
        """Search for sentences containing query sequences."""
        results: Dict[str, List[List[str]]] = {}
        
        for query in queries:
            if query in self.sequence_to_sentences:
                results[query] = [list(sentence) for sentence in self.sequence_to_sentences[query]]
            else:
                results[query] = []
        return results

    def format_results(self, results: Dict[str, List[List[str]]]) -> str:
        """Format results as specified."""
        result = [
            [seq, sentences] for seq, sentences in results.items() 
            if len(sentences) > 0
        ]
        result.sort()
        
        return json.dumps({
            f"Question {self.question_number}": {
                "K-Seq Matches": result
            }
        }, indent=4)

if __name__ == "__main__":
    ...
