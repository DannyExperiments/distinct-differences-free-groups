# Reproduce the checks

From the candidate root, verify the file inventory and run the finite diagnostic.

```sh
shasum -a 256 -c SHA256SUMS.txt
python3 -IB verification/check.py > /tmp/q3471-finite.txt
diff -u receipts/finite.txt /tmp/q3471-finite.txt
```

Build the independent Lean lemmas with the pinned toolchain already installed.

```sh
cd formalization
lake build
lean -DwarningAsError=true Recovery.lean > /tmp/q3471-axioms.txt
diff -u ../receipts/lean-axioms.txt /tmp/q3471-axioms.txt
```

See the [manuscript build](paper/BUILD.md) and the [figure generator](figures/README.md) for the two presentation artifacts. The included workflows pin action commits, and the PDF job pins the TeX Live image by digest. Local validation receipts are in [receipts](receipts/).
