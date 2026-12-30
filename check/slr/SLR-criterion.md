# SLR · Higgs exchange with two scalar trilinears

## Prospective rule A1

This criterion is fixed before evaluating the exported coupling and vertex tables with this check. The historical order discrepancy is known. The earlier inclusive rate was insensitive to it. This is a targeted regression test for SLR[2], SLR[6], SLR[7] and SLR[10].

[Calibbi, Ziegler and Zupan, Eq. (2.5) and Table 2](https://arxiv.org/abs/1804.00009v2) specify the scalar trilinear interaction. After electroweak symmetry breaking its Higgs component couples two new scalar states. Under the chosen electroweak counting, a quartic potential coefficient counts as two powers and the vacuum expectation value as minus one. Consequently a cubic scalar coefficient counts as one power. This power assignment is an implementation convention. The paper specifies the operator, not the generator metadata.

A pair of conjugate charged scalars can scatter elastically through a virtual physical Higgs. At each end take the contribution proportional to the explicit trilinear coefficient, holding scalar mixing angles fixed. Its product with its conjugate at the other end carries order two. Setting each vertex to order two instead would put this amplitude contribution at order four and remove it under an amplitude cap of QED ≤ 2. Other diagrams and portal terms can still contribute, which makes an inclusive rate insufficient.

Require all of the following independently for each model.

1. The unique external Atri declaration in the model input has QED order one. The scalar portal coefficient l1SL has order two.
2. Identify every exported three-scalar vertex containing the physical Higgs and two oppositely charged new states whose coupling expression contains an explicit Atri term. Include all such terms. A term with Atri must be linear in that coefficient. Require order one on each associated coupling.
3. Require at least one pair of mutually conjugate vertices, allowing a self-conjugate set of fields. Each Atri contribution and its conjugate must survive the order-two amplitude limit together. Report the number of distinct unordered vertex pairs.
4. In a synthetic negative control change only the exported order of the selected contributions to two. The source check stays unchanged. No such pair may survive. The old input and export, where available, must also be rejected. Missing evidence is inconclusive.

The check reads declarations and syntax trees only. It verifies the availability of an amplitude term under an explicit coupling-order cut. It makes no claim about numerical cancellations at a parameter point, automatic diagram priorities, physical widths or total scattering rates. The square of an amplitude has a separate order convention.
