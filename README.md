## INTRODUCTION

This is solution to homework from Propositional and Predicate Logic (NAIL062). 
Main purpose of this program is to solve the [Set cover problem](https://en.wikipedia.org/wiki/Set_cover_problem) using [Glucose](https://github.com/audemard/glucose)
SAT solver. The problem is first encoded into CNF format from input file then solver by SAT solver and results are printed.

## DOCUMENTATION

## Problem Description
We are given:
- A universal set \(U\) containing all elements:  
  \(U = \{1, 2, 3,... , n\}\)
- A collection of sets \(S = \{S<sub>1</sub>, S<sub>2</sub>,... , S<sub>m</sub>\}\), where each \(S<sub>i</sub> ⊆ U\)
- An integer \(k\), the **maximum number of sets** we are allowed to choose

**Goal:**  
Select at most \(k\) sets from \(S\) such that their union covers **as many elements of \(U\) as possible** (or all elements if feasible).

Formally:  
Find \(C ⊆ S\) such that:

|C| ≤ k  and  the union of all S<sub>i</sub> in C is equal to U

## Valid input format
Example:
```
3
1 2 3 4 5 6
6
1 2
2 3
3 4
4 5 1
5 6
1
```
Where first line states maximum number of sets we are allowed to choose. 
Second line constains the universe(U).
Third line says how many subsets follows. 
Every next line contains 1 subset we are allowed to choose.

## Encoding

### 1. CNF variables

For each set S<sub>i</sub>, we introduce a Boolean variable x<sub>i</sub>:

x<sub>i</sub> = 1, if S<sub>i</sub> is chosen  
x<sub>i</sub> = 0, if S<sub>i</sub> is not chosen

---

### 2. Coverage clauses

Each element e<sub>j</sub> ∈ U must appear in **at least one chosen set**:

for each e<sub>j</sub> ∈ U:  
  x<sub>1</sub> ∨ x<sub>2</sub> ∨ ... ∨ x<sub>n</sub>

Where S<sub>1</sub>, ..., S<sub>n</sub> are all sets containing e<sub>j</sub>.  

<small>Note: if given element is not contained in any subset, we just ad x<sub>1</sub> and ¬x<sub>1</sub> clausules to ensure solver wont find solution.</small>

**Example:** If e<sub>j</sub> is in S<sub>1</sub> and S<sub>3</sub>, the clause is:

x<sub>1</sub> ∨ x<sub>3</sub>

---

### 3. At most k clauses

To enforce selecting **at most k sets**, we forbid any combination of k+1 sets from being all True:

for each combination {i<sub>1</sub>, ..., i<sub>k+1</sub>} ⊆ {1,...,m}:  
  ¬x<sub>i<sub>1</sub></sub> ∨ ¬x<sub>i<sub>2</sub></sub> v ... v ¬x<sub>i<sub>k+1</sub></sub>

---

### 4. Complete CNF

CNF = (all coverage clauses) ∧ (all at-most-k clauses)

- **Coverage clauses:** ensure that every element is covered.  
- **At-most-k clauses:** ensure that no more than k sets are chosen.

## User documentation

Basic usage:

```
set_cover.py [-i INPUT file] [-o OUTPUT file] [-s SOLVER] [-v VERBROSITY {0,1} (optional)]
```

### `-i`, `--input`  
- **Required:** Yes  
- **Type:** `str`  
- **Description:** Path to the input file to be processed.

### `-o`, `--output`  
- **Required:** Yes  
- **Type:** `str`  
- **Description:** Path to the output file where results will be saved.

### `-s`, `--solver`  
- **Required:** Yes  
- **Type:** `str`  
- **Description:** The SAT solver to use.

### `-v`, `--verb`  
- **Required:** No  
- **Type:** `int`  
- **Choices:** `0`, `1`  
- **Default:** `1`  
- **Description:** Level of detail from the SAT solver. `0` for minimal output, `1` for more verbose output.


## Sample instances

`U6_S7.in`: Universe size 6, 7 subsets, solveable

`U6_S7_not.in`: Universe size 6, 7 subsets, unsolveable

## Full example
### Input
```
3
1 2 3 4 5 6
7
1 2
2 3
3 4
4 5
5 6
1 6
2 5
```

### CNF encoding
```
p cnf 7 41
1 6 0
1 2 7 0
2 3 0
3 4 0
4 5 7 0
5 6 0
-1 -2 -3 -4 0
-1 -2 -3 -5 0
-1 -2 -3 -6 0
-1 -2 -3 -7 0
-1 -2 -4 -5 0
-1 -2 -4 -6 0
-1 -2 -4 -7 0
-1 -2 -5 -6 0
-1 -2 -5 -7 0
-1 -2 -6 -7 0
-1 -3 -4 -5 0
-1 -3 -4 -6 0
-1 -3 -4 -7 0
-1 -3 -5 -6 0
-1 -3 -5 -7 0
-1 -3 -6 -7 0
-1 -4 -5 -6 0
-1 -4 -5 -7 0
-1 -4 -6 -7 0
-1 -5 -6 -7 0
-2 -3 -4 -5 0
-2 -3 -4 -6 0
-2 -3 -4 -7 0
-2 -3 -5 -6 0
-2 -3 -5 -7 0
-2 -3 -6 -7 0
-2 -4 -5 -6 0
-2 -4 -5 -7 0
-2 -4 -6 -7 0
-2 -5 -6 -7 0
-3 -4 -5 -6 0
-3 -4 -5 -7 0
-3 -4 -6 -7 0
-3 -5 -6 -7 0
-4 -5 -6 -7 0
```

### Program output

```
 ############ SOLUTION RESULTS ############
 ✅️ SATISFIABLE
 Chosen sets: 
 [1, 2]
 [3, 4]
 [5, 6]
```

