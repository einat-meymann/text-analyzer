import timeit
import subprocess

def run_task_8(k):
    subprocess.run(
        f"python main.py -t 8 -s Q8_examples/example_1/sentences_small_1.csv -n Q8_examples/example_1/people_small_1.csv -r REMOVEWORDS.csv --windowsize 3 --threshold 2 --fixed_length {k} --pairs Q8_examples/example_1/people_connections_1.json",
        shell=True,
        stdout=subprocess.DEVNULL,  # Suppress stdout
        stderr=subprocess.DEVNULL   # Suppress stderr
    )

if __name__ == "__main__":
    for k in range(0, 6):
        execution_time = timeit.timeit(f"run_task_8({k})", globals=globals(), number=1)
        print(f"K: {k}, Execution Time: {execution_time} seconds")
