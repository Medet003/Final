import timeit
import cProfile
import pstats
from .data_loader import load_csv
from .processors import map_to_scores
from .generators import lazy_scores

def time_compare(csv_path: str):
    rows = list(load_csv(csv_path))

    def use_map_filter():
        return map_to_scores(filter(lambda r: r["score"] > 50, rows))

    def use_generator():
        return list(x for x in lazy_scores(r for r in rows if r["score"] > 50))

    t1 = timeit.timeit(use_map_filter, number=100)
    t2 = timeit.timeit(use_generator, number=100)
    print("map/filter:", t1)
    print("generator:", t2)

def profile_example(csv_path: str):
    cProfile.runctx("list(load_csv(csv_path))", globals(), locals(), filename="profile.out")
    p = pstats.Stats("profile.out")
    p.sort_stats("cumtime").print_stats(20)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python -m smart_analyzer.profiling data.csv")
        sys.exit(1)
    time_compare(sys.argv[1])
    profile_example(sys.argv[1])
