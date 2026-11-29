# The sharp growth of distinct-difference sets in a free group

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/distinct-differences-free-groups/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649936.svg)](https://doi.org/10.5281/zenodo.24649936)
<!-- /verification-workflow-badges -->

At fixed rank (nge2), the maximum size of a distinct-difference configuration of word-metric diameter at most (d) is (Theta_n((2n-1)^{d/3})). This gives the matching lower bound in Blackburn, Smith and Stewart’s Open Problem 4.2. Their Theorem 2.2 supplied the upper bound. [Original question](https://escholarship.org/content/qt09j8n324/qt09j8n324.pdf#page=11)

[Manuscript PDF](paper/main.pdf) · [Complete proof](proof/PROOF.md) · [Interactive example](figures/explore.html) · [Reproduce](REPRODUCIBILITY.md)

## Product encoding

Give many length-(r) reduced words distinct nonzero linear labels. Form a word from two blocks followed by a continuation that encodes the product of their labels. If cancellation hides part of the second block, the difference of its labels depends on the visible portions alone. The two encoded products and that visible difference recover the first block’s label.

![Two reduced words share a prefix and their visible suffixes recover the hidden block](figures/guide.gif)

## Evidence

- [Partial Lean](formalization/) verifies how a common prefix cancels in a difference of linear labels and the algebraic recovery from two products.
- The finite diagnostic counted 392,856 ordered differences across five explicit configurations.
- [Mathematical audit](audits/MATHEMATICS.md) · [Literature review](audits/PRIORITY.md) · [Release status](STATUS.md)

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![A common prefix disappears from a group difference, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->
