def process_line(line):
    parts = line.split(',')
    single_result = {
        'year': int(parts[0]),
        'discipline': parts[1].strip(),
        'country': parts[2].strip(),
        'medal_type': parts[3].strip(),
        'number_of_medals': int(parts[4])
    }
    return single_result

single_results = []
with open('clean_data/results.txt', 'r') as file:
    for line in file:
        if line.strip():
            single_results.append(process_line(line))

print(f"Number of lines: {len(single_results)}")

with open('clean_data/results.txt', 'r') as file:
    first_line = file.readline()
    print(f"First line: {first_line.strip()}")
