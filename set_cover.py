import argparse
import itertools
import subprocess

COVER_SIZE = 0
UNIVERSE = []
SET_FAMILY = []
FAMILY_SIZE = 0
CLAUSULES = []

def print_result(result):
    result = result.stdout.decode('utf-8').split('\n')
    print()
    print(" ############# SOLVER OUTPUT ##############")
    for line in result:
        print(line[1:])

    print()
    print(" ############ SOLUTION RESULTS ############")
    print()
    for line in result:
        if len(line) > 0:
            if (line[0] == "s"):
                if ("SATISFIABLE" in line):
                    print(" ✅️ SATISFIABLE")
                else:
                    print(" ❌️ UNSATISFIABLE")
            if (line[0] == "v"):
                solution = list(map(int, line[2:].split()))
                print(" Chosen sets: ")
                for element in solution:
                    if (element > 0):
                        print(" ", end="")
                        print(SET_FAMILY[element])
                print()
                print()


def call_solver(output_file, solver_name, verbosity):
    with open(output_file, "w") as file:
        file.write("p cnf " + str(FAMILY_SIZE) + " " + str(len(CLAUSULES)) + '\n')
        for clause in CLAUSULES:
            file.write(' '.join(str(lit) for lit in clause) + '\n')

    return subprocess.run(['./' + solver_name, '-model', '-verb=' + str(verbosity), output_file],
                          stdout=subprocess.PIPE)


def encode():
    global CLAUSULES
    for element in UNIVERSE:
        containment_clausule = []
        for i in range(FAMILY_SIZE):
            if (element in SET_FAMILY[i]):
                containment_clausule.append(i + 1)

        if (containment_clausule == []):
            CLAUSULES.append(1)
            CLAUSULES.append(-1)

        containment_clausule.append(0)
        CLAUSULES.append(containment_clausule)

    permutation_set = []
    for i in range(FAMILY_SIZE):
        permutation_set.append(-(i + 1))

    if (FAMILY_SIZE >= COVER_SIZE):
        combinations = itertools.combinations(permutation_set, COVER_SIZE + 1)
        for combination in combinations:
            clausule = []
            for lit in combination:
                clausule.append(lit)
            clausule.append(0)
            CLAUSULES.append(clausule)


def load_instance(file_name):
    global COVER_SIZE
    global UNIVERSE
    global SET_FAMILY
    global FAMILY_SIZE
    
    file = open(file_name, "r")

    try:
        COVER_SIZE = int(file.readline())
        UNIVERSE = list(map(int, file.readline().split()))

        FAMILY_SIZE = int(file.readline())
        for i in range(FAMILY_SIZE):
            subset = list(map(int, file.readline().split()))

            if (subset == []):
                raise Exception()

            SET_FAMILY.append(subset)

    except:
        print("Invalid file format")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", required=True, type=str, help="Input file")
    parser.add_argument("-o", "--output", required=True, type=str, help="Output file")
    parser.add_argument("-s", "--solver", required=True, type=str, help="SAT solver being used")
    parser.add_argument("-v", "--verb", default=1, type=int, choices=range(0, 2), help=(
        "Amount of details from SAT solver."), )
    args = parser.parse_args()

    input_arg = args.input
    output_arg = args.output
    solver = args.solver
    verbosity = args.verb

    load_instance(input_arg)
    encode()
    result = call_solver(output_arg, solver, verbosity)
    print_result(result)
