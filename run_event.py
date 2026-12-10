import sys
import traceback
import test_channels

from time import perf_counter

from lexer import tokenize
from parser import parse, Declaration, Assignment
from symtable import Environment, check_program
from parameters import Cell, evaluate, assign_through
from gc_heap import HeapNode, GCHeap
from test_gc import check


def run(source, timed = 0):
    if (timed == 1):
        start = perf_counter()
    tokens = tokenize(source)
    if (timed == 1):
        end = perf_counter()
        print(f"Total tokenization time: {(end - start) * 1000} ms.")

    if (timed == 1):
        start = perf_counter()
    tree = parse(tokens)
    if (timed == 1):
        end = perf_counter()
        print(f"Total parse time: {(end - start) * 1000} ms.")

    if (timed == 1):
        start = perf_counter()
    check_program(tree)
    if (timed == 1):
        end = perf_counter()
        print(f"Total check time: {(end - start) * 1000} ms.")

    runtime = Environment()
    heap = runtime.heap
    #print("LIVE COUNT", heap.live_count())

    if (timed == 1):
        start = perf_counter()
    for stmt in tree.statements:
        if not isinstance(stmt, (Declaration, Assignment)):
            raise TypeError(f"Unsupported statement: {type(stmt).__name__}")
        value = evaluate(stmt.expr, runtime)
        if isinstance(stmt, Declaration):
            runtime.define(stmt.name, Cell(value))
        elif isinstance(stmt, Assignment):
            assign_through(runtime, stmt.name, value)
    if (timed == 1):
        end = perf_counter()
        print(f"Total running time: {(end - start) * 1000} ms.")
    return runtime

def handle_error(source, error_info):
    error_module = error_info[0].__module__
    error_name = error_info[0].__name__
    error_message = error_info[1]
    tb = error_info[2]
    function = traceback.extract_tb(tb)[-1].name
    error_filename = traceback.extract_tb(tb)[-1].filename.rsplit("\\",1)[-1]

    print(f"{source} failed with {error_module}.{error_name}: {error_message} in {function} in {error_filename}")

def print_variable(variables, variable):
    value = variables.get(variable).value
    print(f"{variable} = {value}")

def print_variables(variables):
    for variable in variables:
        print_variable(variables, variable)

def get_source(source_file, timed):
    with open(source_file, "r", encoding="utf-8") as file:
        source = file.read()
    try:
        runtime = run(source, timed)
    except Exception:
        handle_error(source_file, sys.exc_info())
        return 1
    return runtime

def heap_test():
    heap = GCHeap()
    handles = []

    # stress test
    nodes = 1000
    print(f"Heap stress test: {nodes} expected before and 0 after")
    for i in range(nodes):
        handle = heap.allocate(HeapNode())
        handles.append(handle)
    peak = heap.live_count()
    print(f"Peak live count: {peak}")

    for handle in handles:
        heap.decref(handle)
    remaining = heap.live_count()
    print(f"Live count after release: {remaining}")

    # cyclical test from test_gc
    print("Cyclical references: 2 expected")
    failures = []
    heap3 = GCHeap()
    n1 = heap3.allocate(HeapNode(kind="Node"))
    n2 = heap3.allocate(HeapNode(kind="Node"))

    # n1.next = n2;
    heap3.incref(n2)
    # n2.prev = n1;
    heap3.incref(n1)
    peak = heap3.live_count()
    print(f"Peak live count: {peak}")

    # n1 = null; n2 = null;  (drop BOTH external variable references)
    heap3.decref(n1)
    heap3.decref(n2)
    remaining = heap3.live_count()
    print(f"Live count after release: {remaining}")

    check(
        "refcounting ALONE does not collect the cycle -- both nodes remain alive after both variables go out of scope",
        heap3.is_alive(n1) and heap3.is_alive(n2) and heap3.live_count() == 2,
        failures,
    )
    print("  (this is the expected, documented failure of pure reference counting -- not a bug in your GCHeap)")


def main() -> int:
    timed = 0

    if len(sys.argv)-1 >= 1 and sys.argv[1] != "--pa":
        if len(sys.argv)-1 == 2 and sys.argv[2] == "--timed":
            timed = 1
        program = get_source(sys.argv[1], timed)
        if timed == 1:
            print(f"Python version: {sys.version}")
        print_variables(program._names)

    if (len(sys.argv)-1 == 1 and sys.argv[1] == "--pa"):
        #Part D - PA 9 Testing
        print("Testing PA 9 - GCHeap...")
        heap_test()

        #Part D - PA 10 Testing
        print("\nTesting PA 10 - Channels...")
        failures = []
        message_count = 100000
        consumers = 5
        for capacity in (1, 5, 10):
            start = perf_counter()
            test_channels.stress_test(failures, message_count, consumers, capacity)
            end = perf_counter()
            print(f"Channel capacity: {capacity}")
            print(f"Message count: {message_count}")
            print(f"Elapsed time: {(end - start)} s")
            print(f"Throughput: {message_count / (end - start)} messages per second")
    return 0

if __name__ == "__main__":
    sys.exit(main())
