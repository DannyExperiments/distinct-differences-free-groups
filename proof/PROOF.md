# Q3471: The sharp growth of distinct-difference sets in a free group

**Theorem.** Fix the free rank n≥2 and let q=2n−1. For the standard word metric, the maximum size m(n,d) of a distinct-difference configuration of diameter at most d is Θ_n(q^(d/3)) as the integer d tends to infinity.

**Exact source.** Simon R. Blackburn, Emma K. A. Smith and Luke D. J. Stewart, *Subsets of free groups with distinct differences*, Combinatorial Theory 5(4), article 1, [§4, Open Problem 4.2, printed p. 10, PDF p. 11](https://escholarship.org/content/qt09j8n324/qt09j8n324.pdf#page=11):

> As d → ∞ with n fixed, is it the case that m(n, d) = (2n−1)^(d/3+O(1))?

The exponent is rendered in plain text. This is the [pinned Q3471](https://github.com/10m-u/open-problems-catalog); the matching upper bound is already Theorem 2.2 of the source. We give the lower bound without the earlier polynomial loss. A difference is ordered: g⁻¹h for distinct g,h, not an unoriented path.

## 1. A large injectively labelled set of reduced words

Fix one generator letter a. Let V_r consist of all reduced words of length r beginning and ending in a, for r≥3. To obtain a lower bound, take any reduced word of length r−2 beginning in a and append a letter that is neither the inverse of its last letter nor a⁻¹, followed by a. This gives at least q^(r−3) distinct words. As a subset of the words beginning in a, V_r also has size M≤q^(r−1).

Let p be a prime with 4q^r<p<8q^r, by Bertrand's postulate. Encode the q+1 actual letters by distinct residues in F_p via an injection l. Choose the coefficients c_1,…,c_r independently and uniformly in F_p, and define
```
H(v) = sum_{i=1}^r c_i l(v_i).
```
For any distinct words v,w the probability of H(v)=H(w) is 1/p, by conditioning on the coefficients other than one at a position where the letters differ. Also, since each word begins with a, we may take l(a)≠0 so each individual H(v)=0 has probability 1/p. The expected total of zero-valued words and unordered colliding pairs is (M+binom(M,2))/p < M/2. Choose coefficients with total at most this expectation. Remove all zero-valued words and all but one word from each nonzero label class. Discarding k−1 duplicate words in a class of size k costs no more than its binom(k,2) collision count. The resulting subset V⊆V_r has |V|≥M/2 and H is injective and nonzero on V.

The linear form is only used to obtain an additive dependence on literal letter positions. We do not require it to be injective on all reduced words. If desired one can choose the coefficients deterministically by conditional expectation: for each bad event just test whether some unassigned coefficient has a nonzero multiplier, giving conditional probability 1/p; otherwise the event has probability 0 or 1 according to the already assigned sum. At each position choose the least residue minimizing the sum of these conditional probabilities. This is a finite deterministic algorithm, polynomial in the size of the enumerated word list and field size, with no claim of being polynomial in r alone.

## 2. Multiply labels and append the product

There are q^(r+2) reduced continuations of length r+2 from the endpoint letter a. This is at least 9q^r>p, since q≥3. Assign each field element x a distinct such continuation E(x). For each A,B∈V make the word
```
W(A,B) = A B E(H(A)H(B)).
```
It is reduced at both joins: A ends and B begins in a, and E was chosen to follow a. It has length 3r+2. The words are distinct by their first 2r letters. Let D_r contain all |V|² of them.

## 3. Every difference identifies its ordered pair

For words X,Y of the same length L, the reduced form of X⁻¹Y deletes exactly their common prefix, say of length k. The two remaining suffixes have length L−k and start at different letters. The length of the difference therefore determines k, and splitting its reduced word into two equal halves recovers the ordered pair of suffixes (invert the first half).

Suppose W(A,B)⁻¹W(C,D)=W(A′,B′)⁻¹W(C′,D′) for two ordered pairs of distinct words. They have the same k and the same two corresponding suffixes. In either pair the first 2r letters cannot be identical, so k<2r. In all cases their continuation blocks match correspondingly, giving
```
H(A)H(B) = H(A′)H(B′),
H(C)H(D) = H(C′)H(D′).
```

* If k≤r, the ordered suffixes contain the entire second blocks, so B=B′ and D=D′. Their labels are nonzero. Divide the two field equalities and use injectivity to get A=A′ and C=C′.
* If r<k<2r, then A=C and A′=C′. With j=k−r, B and D agree at their first j positions, and so do B′ and D′. The ordered suffixes give B_i=B′_i and D_i=D′_i for i>j. Therefore the coordinatewise linear label satisfies
```
H(B)-H(D) = H(B′)-H(D′) ≠ 0.
```
  Nonzero follows since B≠D and H is injective. Subtract the two product equalities, divide by this common nonzero difference, and get H(A)=H(A′). Since H(A)≠0, the original equalities then also give H(B)=H(B′) and H(D)=H(D′). Injectivity recovers all four blocks.

Thus the equal differences arise only from the same ordered pair. This works including k=0 and when the shorter uncancelled blocks are only one letter long.

## 4. Diameter and all sufficiently large integer d

Both endpoints have length 3r+2, so the diameter is at most 6r+4. Also |D_r|≥q^(2r−6)/4. For any sufficiently large integer d, choose r=floor((d−4)/6). Then 6r+4≤d and 2r−6≥d/3−28/3. This gives a positive constant depending only on n times q^(d/3). Together with the source's upper bound it proves the claimed order.

## Literature boundary, 2026-11-29

The [publisher's final paper](https://doi.org/10.5070/C65465667), [accepted author manuscript](https://pure.royalholloway.ac.uk/ws/files/67350037/free_ddcs.pdf), and [arXiv v1](https://arxiv.org/abs/2307.03627v1) were checked. The source's Theorem 3.2 assigns independent suffixes and deletes collision witnesses, incurring a polynomial loss in d. The proof above instead correlates the suffix labels across all cancellation depths via a single bilinear product, and discards only label collisions on a half-block before the construction. Earlier abelian or grid Sidon-set constructions do not directly handle the varying longest common prefix of reduced words. Searches for later work by title, DOI and authors, including the 2026 seminar abstract, did not locate a matching sharp bound or this product construction. This is a bounded check, not an assertion of priority or peer review.
