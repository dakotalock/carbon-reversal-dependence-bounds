# Carbon reversal risk when dependence is unknown

**A decision screen with synthetic inputs, not an estimate for any real project.** A portfolio's expected lost mass can be calculated from individual project loss probabilities. Its chance of exceeding a loss reserve cannot, unless dependence is constrained. This note applies the classical sharp Bernoulli tail bound to equal-sized carbon storage tranches and supplies compressed, exact joint distributions that reproduce both endpoints.

## Same four risks, very different reserves

Consider four 1,000-tCO₂ tranches with probabilities 2%, 4%, 8%, and 12% of complete reversal over the **same** accounting horizon. The numbers and binary model are illustrative. A 1,000-tonne reserve fails to cover losses if at least two tranches reverse.

- **2.0951%** chance of shortfall if independent.
- **0–13%** chance of shortfall if only the four marginal probabilities are known. Both endpoints can occur with those exact marginals.
- The same expected loss, **260 tCO₂**, in every joint model. An average does not determine the probability of shortfall.

If an analyst requires a 5% shortfall ceiling and does not have credible dependence data, this example cannot justify a one-tranche reserve. A two-tranche reserve still has a worst-case 6% chance of shortfall. A three-tranche reserve reduces that upper bound to 2%, because all four would have to reverse. These are model implications, not recommendations about crediting real projects.

## Sharp bound and a small certificate

Let X_i indicate whether equal-sized tranche i reverses by horizon T, P(X_i=1)=p_i, and S=ΣX_i. Sort p_i from largest to smallest. The worst-case tail probability q=P(S≥k) is

    U_k(p) = min(1, min over j=0,…,k−1 of Σ_{i>j} p_i / (k−j)).

After setting aside the j largest probabilities, at least k−j of the remaining tranches must reverse on the tail event. Apply the expectation bound to their count. The sharp lower bound is 1−U_(n−k+1)(1−p), by complementing every indicator.

### Why the upper bound is attainable

Take q=U_k(p). For 0<q<1, put joint mass a_i=min(p_i,q) for each positive indicator into a class of total probability q, and the remaining mass b_i=p_i−a_i into its complement.

1. Σ min(p_i,q)≥kq. If at least k of the p_i are above q, this is immediate. Otherwise let j be their number; then Σ min(p_i,q)=jq+Σ_{i>j}p_i≥kq by the defining bound.
2. At most k−1 of the b_i are positive, because q≥the k-th largest p_i. Indeed each tail sum used in the bound contains at least k−j terms at least that large.
3. In the first class use marginals a_i/q. Their sum is ≥k. To realize them with a count always ≥k, place consecutive intervals of these lengths on a line, draw a uniform offset in [0,1), and mark each interval hit by the offset plus an integer. Each interval has length ≤1, so it gets at most one hit almost surely, its hit probability equals its length, and the total number of hits is the floor or ceiling of the total length. In the complementary class use marginals b_i/(1−q); fewer than k coordinates can ever be positive. For q=0 or q=1, use the line construction directly; respectively, fewer than k coordinates can be positive, or Σp_i≥k.

The fractional parts of interval endpoints partition offset space: within each partition the realized pattern is constant. Our implementation uses those partitions and rational weights rather than a simulation. The upper witness has at most 2(n+1) support rows, and complementing produces the lower witness. Each row is a probability and a binary reversal pattern an independent reviewer can check.

## When it is useful, and when it isn't

- Estimate inputs at a common vintage, horizon, and loss definition. Don't model partial or uneven losses as equal all-or-nothing tranches unless that is a defensible simplification; a different mass-weighted event needs a different calculation.
- Treat dependence as unknown unless backed by shared-hazard analysis or joint observations. For example, co-located projects can share exposure to the same event. “Different registry entries” is not evidence of independence.
- If the marginals have simultaneous rectangular uncertainty, the conservative upper risk is U_k evaluated at all marginal upper endpoints. This follows from monotonicity of every tail sum ratio. It does not apply a probabilistic coverage correction or estimate the p_i.
- Report expected loss and the dependence-robust shortfall range separately. If the range straddles a decision threshold, obtain joint evidence or report that the threshold cannot be certified from marginals alone. A risk screen is not proof of durable removal or a full carbon ledger.

## Reproduce

Python 3.10+; standard library only.

    python bounds.py
    python -m unittest -v

The program prints the synthetic risk curve and a joint witness. Tests verify normalization, every input marginal, and both attained tail probabilities for 500 seeded synthetic portfolios, including degenerate probabilities and boundary cases.

## Prior work

- [Padmanabhan and Natarajan, Tree Bounds for Sums of Bernoulli Random Variables](https://arxiv.org/abs/1910.06321): reviews marginal-only bounds and develops bounds using dependence information. The sharp marginal bound is classical, not a novelty claim.
- [The carbon at risk measure for managing carbon removal risk and guiding portfolio construction](https://www.nature.com/articles/s41558-026-02785-9): primary application context on carbon-removal portfolio loss and correlated reversals. The synthetic example here is independent of their scenarios.
