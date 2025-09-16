"""Module for file preprocessing operations."""
import re
import json
from typing import List, Dict, Optional, Union, TypeAlias

PUNCTUATION_REGEX = r'[^a-zA-Z0-9\s]'
NAME = 0
OTHER_NAMES = 1

Person: TypeAlias = List[Union[List[str], List[List[str]]]]
PeopleList: TypeAlias = List[Person]

class Preprocessing:
    """Class for preprocessing operations."""
    def __init__(self, question_number: int, names_file_path: str, sentences_file_path: str, remove_words_file_path: str, result_file_path: Optional[str] = None) -> None:
        """Initialize the Preprocessing class."""
        self.question_number: int = question_number
        self.names_file_path: str = names_file_path
        self.sentences_file_path: str = sentences_file_path
        self.remove_words_file_path: str = remove_words_file_path
        self.result_file_path: Optional[str] = result_file_path
    
    def do_preprocessing(self) -> str:
        """Process people and sentences files and save results to JSON file."""
        if self.sentences_file_path:
            sentences_list = self.preprocess_sentences()
        else:
            sentences_list = []
        
        if self.names_file_path:
            people_list = self.preprocess_people()
        else:
            people_list = []
        
        if self.result_file_path:
            with open(self.result_file_path, "w") as file:
                json.dump(self.format_to_json(people_list, sentences_list), file, indent=4)
        
        return json.dumps(self.format_to_json(people_list, sentences_list), indent=4)
    
    def preprocess_sentences(self) -> List[List[str]]:
        """Process sentences from input file, cleaning and formatting each sentence into a list of words."""
        raw_sentences_list = self.get_file_output(self.sentences_file_path).split("\n")
        sentences_list = []
        remove_words = self.get_remove_words()
        
        for sentence in raw_sentences_list:
            if sentence != '' and sentence != 'sentence':
                clean_sentence = self.clean_text(sentence, remove_words)
                if clean_sentence != '':
                    sentences_list.append(clean_sentence.split())
        
        return sentences_list
    
    def preprocess_people(self) -> PeopleList:
        """Process people from input file, cleaning and formatting each person's primary name and alternative names."""
        raw_people_list = self.get_file_output(self.names_file_path).split("\n")
        processed_names: PeopleList = []
        people_list: PeopleList = []
        remove_words = self.get_remove_words()
        
        for person in raw_people_list:
            names = person.split(",", 1)
            
            if len(names) == 2 and names != ['Name', 'Other Names']:
                name: List[str] = self.clean_text(names[NAME],remove_words).split()
                other_names: List[List[str]] = []
                
                for other_name in names[OTHER_NAMES].split(","):
                    if other_name != '':
                        other_names.append(self.clean_text(other_name,remove_words).split())
                
                cleaned: Person = [name, other_names]
                if cleaned != [] and name != '':
                    processed_names.append(cleaned)
        
        processed_names_unique = self.remove_duplicate_names(processed_names)
        for name_unique, other_names_unique in processed_names_unique: 
            people_list.append([name_unique, other_names_unique])
        
        return people_list

    def get_remove_words(self) -> List[str]:
        """Get list of words that should be removed during text processing."""
        if self.remove_words_file_path:
            remove_words = self.get_file_output(self.remove_words_file_path)
            return remove_words.split()
        else:
            return []

    def clean_text(self, text: str, remove_words: Optional[List[str]] = None) -> str:
        """Clean and normalize input text by converting to lowercase, removing punctuation, unwanted words, and excess whitespace."""
        if remove_words is None:
            remove_words = []  # Initialize to an empty list if None
        text = text.strip('"')
        text = self.convert_to_lowercase(text)
        text = self.remove_punctuation(text)
        text = self.remove_unwanted_words(text, remove_words)
        text = self.remove_consecutive_whitespace(text)
        text = self.remove_outer_whitespace(text)
        return text

    def get_file_output(self, file_path: str) -> str:
        """Read and return contents of a file."""
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()

    def convert_to_lowercase(self, text: str) -> str:
        """Convert text to lowercase."""
        return text.lower()

    def remove_punctuation(self, text: str) -> str:
        """Remove all punctuation marks from text, replacing them with a single space."""
        cleaned_text = re.sub(rf'{PUNCTUATION_REGEX}', ' ', text)
        cleaned_text = re.sub(r'\s+', ' ', cleaned_text)
        return cleaned_text.strip()

    def remove_unwanted_words(self, text: str, remove_words: Optional[List[str]] = None) -> str:
        """Remove all words that appear in the remove file."""
        if remove_words is None:
            remove_words = []  # Initialize to an empty list if None
        words_to_remove = set(remove_words)
        words = text.split()
        filtered_words = [word for word in words if word.lower() not in words_to_remove]
        filtered_words_combined = ' '.join(filtered_words)
        return filtered_words_combined

    def remove_consecutive_whitespace(self, text: str) -> str:
        """Remove multiple consecutive whitespaces, replacing them with a single space."""
        return re.sub(r'\s+', ' ', text).strip()

    def remove_outer_whitespace(self, text: str) -> str:
        """Remove whitespaces from the beginning and end of text."""
        return text.strip()

    def split_into_words(self, text: str) -> List[str]:
        """Split text into a list of words, removing empty strings."""
        return [word for word in text.split() if word]

    def remove_duplicate_names(self, people_list: PeopleList) -> PeopleList:
        """Remove duplicate names from list of people, keeping first occurrence."""
        seen_names = set()
        unique_names = []
        
        for person in people_list:
            name_tuple = (tuple(person[NAME]), tuple(tuple(other) for other in person[OTHER_NAMES]))
            if name_tuple not in seen_names:
                seen_names.add(name_tuple)
                unique_names.append(person)
        
        return unique_names

    def debug_print(self, text: str) -> None:
        """Print text with escape sequences visible."""
        print(repr(text))

    def format_to_json(self, people_list: PeopleList, sentences_list: List[List[str]]) -> Dict[str, Dict[str, List[List[str]]]]:
        """Format preprocessed data into required JSON structure."""
        if people_list is None:
            people_list = []
        if sentences_list is None:
            sentences_list = []

        result = {
            f"Question {self.question_number}": {
                "Processed Sentences": sentences_list,
                "Processed Names": people_list
            }
        }
        return result
