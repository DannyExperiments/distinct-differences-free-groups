# Q3471 / #103 — free-group distinct differences

**Assessment.** High confidence in the question match. Moderate confidence in novelty after a bounded primary-source search.

```text
A | B | E(H(A)H(B))   and   C | D | E(H(C)H(D))
    common initial segment removed
             ↓
ordered surviving suffixes + their two product labels
```

Blackburn–Smith–Stewart, Open Problem 4.2, ask for the fixed-rank estimate $m(n,d)=(2n-1)^{d/3+O(1)}$. Their Theorem 2.2 supplies the upper bound, and Theorem 3.2 gives a lower bound with loss $(d/3)^{4/3}$ times a rank-dependent constant. Their abstract's “approximately” refers to the exponential rate. The packet gives the matching lower bound at constant-factor precision for each fixed $n\ge 2$. [Published paper](https://escholarship.org/content/qt09j8n324/qt09j8n324.pdf#page=11)

The source's construction picks independent random continuations and estimates collisions at each common-prefix length. The packet assigns a product label to each pair of blocks. If cancellation passes the first block, differencing the two labels removes the unknown prefix in the second-block label. The construction therefore avoids the loss from summing collision estimates. The companion question 4.1 concerns explicit construction. The packet gives a deterministic conditional-expectation implementation with word enumeration, so any discussion of 4.1 should specify complexity in the enumerated list and field size. Theorem 4.3 and Open Problem 4.4 concern other groups and are outside this claim. [Author manuscript, §§3–4](https://pure.royalholloway.ac.uk/ws/files/67350037/free_ddcs.pdf)

I checked title, author and keyword searches for sharp constant-factor lower bounds and looked for Stewart's earlier constructions in the deposited thesis. Related material includes small fixed diameters, abelian Sidon constructions and diameter bounds for other groups. I found no primary source establishing the same fixed-rank constant-factor lower bound. [Stewart's thesis](https://pure.royalholloway.ac.uk/files/51442853/2023StewartLPhD.pdf)
