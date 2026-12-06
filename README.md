# The sharp angular Lipschitz constant for entropy with classical conditioning

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0 · 6 December 2026

[Paper (PDF)](paper.pdf) · [TeX source](paper.tex) · [Problem page](https://ghoulrabbit.github.io/conditional-entropy-angle/)

## How tight is the Bures-angle Lipschitz bound for conditional entropy with a classical conditioning register?

The exact optimal linear coefficient is twice the square root of an explicit one-variable strongly convex minimum. Two classical labels suffice for the sharp infinitesimal slope, and a second label strictly increases it in all sufficiently large system dimensions. The formula applies to countable conditioning and is already sharp for commuting states.

Liu et al. ask about tightness of Equation (9) in Section II.B. Reeb and Wolf give the sharp single-label variance. Tan and Tan already prove fully quantum upper bounds and Berta et al. obtain a sharp trace-distance modulus. Here the optimal constant is for angular distance and classical conditioning.

[Liu, Kanitschar, Arqand and Tan (2023)](https://arxiv.org/abs/2210.04874v2) · [Reeb and Wolf, Theorem 8](https://arxiv.org/abs/1304.0036) · [Tan and Tan, Theorem 1](https://arxiv.org/abs/2610.25299v1) · [Berta et al., Theorem 1.1](https://arxiv.org/abs/2607.24687)

## 用 Bures 夹角控制带经典条件寄存器的量子条件熵，最佳 Lipschitz 常数是多少？

本文求出原论文第二节 B 部分追问的最佳线性常数，只须在一个实变量上取极小。最多两个经典标签就能实现极限斜率；维数足够大时，第二个标签会严格增大最坏斜率。条件寄存器可以有可数多个标签。

## Verification

The PDF gives the analytic proofs. The verification script checks finite examples. Lean formalization and external peer review are pending. [Script](verify.py) · [Recorded output](verification.txt).

PDF SHA-256 e26b1c7488e1c66bec560c492377cd2f94d6e68c3656b50d6749bd5f94bdfd29.

## Citation

Zirun Nie. The sharp angular Lipschitz constant for entropy with classical conditioning. Preprint, version 1.0, 6 December 2026. https://ghoulrabbit.github.io/conditional-entropy-angle/
