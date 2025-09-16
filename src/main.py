import argparse
import json
import preprocessing as prep
import sequence_counter as sc
import people_counter as pc
import search_engine as se
import context_finder as cx
import people_graph as pg
import connection_finder as cf
from input_validator import validate_inputs, print_invalid_input

def readargs(args=None):
    """Read command line arguments."""
    parser = argparse.ArgumentParser(
        prog='Text Analyzer project',
    )
    # General arguments
    parser.add_argument('-t', '--task',
                        help="task number",
                        required=True
                        )
    parser.add_argument('-s', '--sentences',
                        help="Sentence file path",
                        )
    parser.add_argument('-n', '--names',
                        help="Names file path",
                        )
    parser.add_argument('-r', '--removewords',
                        help="Words to remove file path",
                        )
    parser.add_argument('-p', '--preprocessed',
                        action='append',
                        help="json with preprocessed data",
                        )
    # Task specific arguments
    parser.add_argument('--maxk',
                        type=int,
                        help="Max k",
                        )
    parser.add_argument('--fixed_length',
                        type=int,
                        help="fixed length to find",
                        )
    parser.add_argument('--windowsize',
                        type=int,
                        help="Window size",
                        )
    parser.add_argument('--pairs',
                        help="json file with list of pairs",
                        )
    parser.add_argument('--threshold',
                        type=int,
                        help="graph connection threshold",
                        )
    parser.add_argument('--maximal_distance',
                        type=int,
                        help="maximal distance between nodes in graph",
                        )
    parser.add_argument('--qsek_query_path',
                        help="json file with query path",
                        )
    return parser.parse_args(args)

def main():
    """Main function."""
    args = readargs()
    
    # Validate inputs
    if not validate_inputs(args):
        print_invalid_input()
        exit()
    
    data = None
    question_number = int(args.task)
    
    if args.preprocessed:
        try:
            with open(args.preprocessed[0], "r") as file:
                data = json.load(file)
        except:
            print_invalid_input()
            exit()
    else:
        names = args.names if args.names else None
        sentences = args.sentences if args.sentences else None
        remove_words = args.removewords if args.removewords else None

        preprocessor = prep.Preprocessing(question_number=question_number, names_file_path=names, sentences_file_path=sentences, remove_words_file_path=remove_words)
        data = preprocessor.do_preprocessing()
        data = json.loads(data)

    if args.task == "1":
        #preprocessor = prep.Preprocessing(1, args.names, args.sentences, args.removewords)
        #data = preprocessor.do_preprocessing()
        print(json.dumps(data, indent=4))

    else:   
        try:
            question_header = list(data.keys())[0]
            people = data[question_header]["Processed Names"]
            sentences = data[question_header]["Processed Sentences"]
        except Exception as e:
            print_invalid_input()
            exit()
        
        if question_number == 2:
            sequence_counter = sc.SequenceCounter(question_number=2, sentences=sentences, n=args.maxk)
            sequence_counter.count_sequences()
            print(sequence_counter.format_results())

        elif question_number == 3:
            people_counter = pc.PeopleCounter(question_number=3, sentences=sentences, people=people)
            people_counter.count_mentions()
            print(people_counter.format_results())

        elif question_number == 4:
            engine = se.SearchEngine(question_number=4)
            engine.build_index(sentences)
            queries = engine.load_kseq_query_file(args.qsek_query_path)
            results = engine.search(queries)
            print(engine.format_results(results))
        
        elif question_number == 5:
            finder = cx.ContextFinder(question_number=5, sentences=sentences, people=people, n=args.maxk)
            finder.create_context_mapping()
            print(finder.format_results())

        elif question_number in (6, 7, 8):
            if args.windowsize >= len(sentences):
                print_invalid_input()
                exit()
            graph = pg.PeopleGraph(question_number=6, people=people, sentences=sentences, window_size=args.windowsize, threshold=args.threshold)
            results = graph.generate_graph()
            if question_number in (7, 8):
                is_exact = False
                if question_number == 8:
                    is_exact = True
                    finder = cf.ConnectionFinder(question_number=question_number, 
                                                graph_data=results, 
                                                path_length=args.fixed_length)
                else:
                    finder = cf.ConnectionFinder(question_number=question_number, 
                                                graph_data=results, 
                                                path_length=args.maximal_distance)
                with open(args.pairs, "r") as file:
                    pairs_to_check = json.load(file)["keys"]
                results = finder.check_connections(pairs_to_check, is_exact)
                results = finder.format_results(results)
            else:
                results = graph.format_results(results)
            print(results)
        
        else:
            print_invalid_input()
            exit()

if __name__=="__main__":
    main()
