# Fix the function below so it's result can be used. Then add more code to a) read each line from clean_data/results.txt into a single_results variable using the process_line function b) print the number of lines of results stored c) print the first line inside the clean_data/results.txt file.

def process_line (line):
    parts = line.split (',')
    single_result = {
        'year': int (parts [0]),
        'discipline': parts [1]. strip (),
        'country': parts [2]. strip (),
        'medal_type': parts [3]. strip (),
        'number_of_medals': int (parts [4])
    }
    
