# Q3471 independent proof review

**High confidence.** The argument answers Open Problem 4.2 in the published paper with the same ordered difference convention, and inherits the matching upper bound from Theorem 2.2. [Published source](https://escholarship.org/content/qt09j8n324/qt09j8n324.pdf#page=11)

Diagram of a candidate vertex and its comparison with another:

    X = A | B | E(H(A)H(B))
    Y = C | D | E(H(C)H(D))
        [common initial k letters][unequal next letters ...]

No conjugation or cyclic reduction is involved. In X⁻¹Y the adjacent inverse letter pairs remove exactly the common initial k letters. Because X and Y have equal length, the resulting length fixes k, and the two halves recover the ordered terminal segments. The segment containing the appended field encoding is present in its entirety since X≠Y implies k<2r. I checked the boundary k=r: both second blocks are still fully present and the first case applies. For k>r, A=C and A′=C′. The first k−r positions in each second-block pair cancel in its label difference, and the two ordered recovered tails make those differences equal across comparisons. Injectivity on V makes the common difference nonzero. Subtraction of the recovered products gives the first-block label, and division by its nonzero value gives both second-block labels. This handles product-label collisions without a global product-injectivity assumption.

The hash expectation is below M/2, since M≤q^(r−1) and p>4q^r. A label class of size h costs h−1 deletions against h(h−1)/2 counted collisions. The lower bound on V_r is valid already at r=3 since at most two letters are forbidden for the penultimate slot; the appendage has at least 9q^r available strings, above the prime bound. Length 3r+2 gives the claimed diameter by the triangle inequality, and the floor loses only a bounded exponent. Replayed the finite check on 392,856 ordered differences; it corroborates but is not needed for the symbolic argument. The result is sharp up to a rank-dependent constant and does not claim an optimal leading constant or adjudicate the source’s neighboring notion of good explicit construction.
