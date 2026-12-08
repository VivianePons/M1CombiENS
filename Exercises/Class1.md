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
* Prove that $P_n = \sum_{k=0}^{n-1} \frac{n!}{k!}$ 

