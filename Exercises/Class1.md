## Exercise 1

Our goal is to find and implement the classical combinatorial algorithms to manipulate the set of permutations of a given set with distinct values.

* How many permutations are there of a set of distinct values of size `n` ?
* List the permutations of `1,2,3` in lexicographic order. What are the possible first letters? How many permutations do we get starting with each letter? 
* Describe a recursive algorithm to generate all permutations of a given set with distinct values.
* Suppose that $0 \leq k \leq n!$ is the *rank* of a permutation in the list. How can you compute what is its first letter?

## Exercise 2

Following the model of the `MyBinaryWords` class created during the lecture, implement a `MyPermutations` class (in SageMath) to represent the set of permutations of a given finite set. Your class must

* take a list of values at construction (we assume that all values are distinct) 
* implement a `cardinality` method
* implement a recursive `__iter__` method to iterate through permutations of the set in lexicographic order (the order of the letters is the one given at construction).
* implement recursive `rank` and `unrank` methods compatible with the iteration 
* implement a `first` `next` and `random_element` method

## Exercise 3

* Take the list the permutations of `1,2,3` in lexicographic order. Compute the number of values which change between each two elements of the list (for the first element of the list, we consider that all the values are changed).
* Find a recursive formula for $P_n$ the total number of modified values when listing the permutations
* Prove that 

$$P_n = \sum_{k=0}^{n-1} \frac{n!}{k!}$$

* Remember that $e^x = \sum_{k=0}^{+\infty} \frac{x^k}{k!}$. Deduce that the complexity of the iteration of permutations (for the number of changed values) is in constant amortized time.

## Exercise 4

Read the Wikipedia page of the [Steinhaus–Johnson–Trotter algorithm](https://en.wikipedia.org/wiki/Steinhaus%E2%80%93Johnson%E2%80%93Trotter_algorithm) which describes an Hamiltonian path to iterate through the permutations.

* When are two permutations considered adjacent?
* Give the list of permutations of size 3 following the algorithm
* Implement this iteration into your class

## Exercise 5

Create a new class called MultiPermutations which represent permutations of a set with certain values being repeated, for example `1,1,2,3`. 
* Compute the cardinality using a recursive algorithm
* Adapt the previous classical methods (iter, rank, unrank, etc.) to multi permutations

