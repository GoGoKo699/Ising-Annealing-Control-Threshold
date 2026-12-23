# From one spin to the preparation threshold

[Reading bridge](BRIDGE.md) · [Scientific account](../science/README.md) · [Finite checks](../verification/README.md)

The first twelve milestones build the observable path and connect it to two kinds of measurements. The next eighteen use those tools to prove the threshold, construct protocols and test what changes after a reduction. Section numbers refer to [Mbeng, Russomanno and Santoro](https://arxiv.org/html/2009.09208v2). Each entry points to the proof or example behind its question.

## Background and preliminaries

### M01 · Which state does the pin select?

Compare the energy of an aligned chain, a reversed chain and a string with one wall. The pin resolves the two aligned orientations.

Starting point · [Control problem](../science/model.md) · Notes, section 2

### M02 · What can the controller change?

Separate the fixed spatial bond pattern from the common multiplier and the individually driven transverse fields. Identify the two endpoint states.

Builds on M01 · [Control problem](../science/model.md) · Notes, section 2

### M03 · Why constrain a ratio?

Read the pairwise field inequalities even when all fields vanish. A common energy rescaling does not improve the available contrast.

Builds on M02 · [Control problem](../science/model.md) · Notes, section 2

### M04 · Why introduce strings of Pauli matrices?

Multiply the one-spin strings first. Then locate the one anticommuting factor that survives between strings on different sites.

Builds on M01 · [Mode reduction](../science/modes.md) · Notes, section 1

### M05 · How does locality reappear?

Cancel identical string tails to recover the pin, the transverse fields and the bonds as neighboring pairs. Track the minus sign on the odd string.

Builds on M04 · [Mode reduction](../science/modes.md) · Notes, sections 1–2

### M06 · Where does the extra coordinate go?

Pair the odd and even coordinates by a singular value decomposition. Count all independent signs to see why the extra zero direction adds no spin degeneracy.

Builds on M05 · [Mode reduction](../science/modes.md) · Notes, sections 6.1–6.2

### M07 · Which gap is physical?

Recover twice the smallest row singular value. Check the factor of two on a single spin in crossed fields.

Builds on M06 · [Mode reduction](../science/modes.md) · Notes, section 3.1.1

### M08 · Which direction is stable?

Solve one transpose equation in both directions. A product of multipliers describes the amplification of residuals over an interval.

Builds on M07 · [Gap proof](../science/gap.md) · Notes, section 6.2

### M09 · What travels down the path?

Derive the real orthogonal evolution from the commutator. Interpret its first-to-last matrix element as a last-spin measurement.

Builds on M05 · [Mode reduction](../science/modes.md) · Notes, section 7.1

### M10 · How can correlations certify the whole string?

Evolve a two-point matrix. Trace its final paired blocks against negative modes to count the expected number of violations.

Builds on M06, M09 · [Mode reduction](../science/modes.md) · Notes, section 7.2

### M11 · Why use two error criteria?

Use the endpoint to rule out success and the defect count to guarantee success. A single domain wall distinguishes the implications.

Builds on M09, M10 · [Mode reduction](../science/modes.md) · Notes, section 7.2

### M12 · Which problem is being optimized?

Combine the initial state, boundary condition, mode spectrum and readout. Distinguish a continuous path from the time parametrization used to traverse it.

Builds on M03, M07, M11 · [Control problem](../science/model.md) · Notes, sections 6–7

## The control threshold and its consequences

### M13 · Where must even an informed path pass?

Put weak bonds next to the pin. Continuity forces a field scale where every local ratio satisfies the inequalities needed on its half of the chain.

Builds on M08, M12 · [Gap proof](../science/gap.md)

### M14 · Why does the interface trap a mode?

Cancel all interior residuals with a positive profile. Compare the growth from the left to the decay on the right.

Builds on M13 · [Gap proof](../science/gap.md)

### M15 · What sets the crossover width?

Taper the two ends and translate each endpoint layer toward the middle. Identify the change when the decay length reaches the chain length.

Builds on M14 · [Gap proof](../science/gap.md)

### M16 · How does a front provide a lower gap bound?

Solve from each outer boundary while omitting the equation containing the changing field. Bound amplification by a geometric sum.

Builds on M08, M13 · [Gap proof](../science/gap.md)

### M17 · Why does a quarter appear in the exponent?

Balance distance against local amplification. Maximize the product of the traversed and remaining fractions of the chain.

Builds on M16 · [Gap proof](../science/gap.md)

### M18 · When is the gap bounded away from zero?

Above twofold contrast both recurrences can contract uniformly. Combine the construction with the forced crossing to compare informed and uninformed control.

Builds on M15, M17 · [Gap proof](../science/gap.md)

### M19 · Can a constant gap imply constant time?

Track mean position on the observable path. The commutator with position bounds speed, and a successful end spin requires travel of order the length.

Builds on M09, M11, M18 · [Endpoint proof](../science/obstruction.md)

### M20 · How long can the pin remain localized?

Use monotonicity to split the run into two intervals. Identify the active outer end and decay ratio for each truncated chain.

Builds on M13, M19 · [Endpoint proof](../science/obstruction.md)

### M21 · Why is a small global gap harmless to this estimate?

Apply the reverse triangle inequality only on the restricted intervals. A uniformly isolated zero vector there can have bounded derivatives.

Builds on M20 · [Endpoint proof](../science/obstruction.md)

### M22 · What cancels the moving vector’s derivative?

Solve on the odd coordinates for a first-order correction. Check why the cut edge sees zero correction after reconnecting the discarded sites.

Builds on M21 · [Endpoint proof](../science/obstruction.md)

### M23 · How does localization prevent preparation?

Compare forward and backward vectors at the cut. Combine their small overlap with the speed bound to exclude both short and intermediate times.

Builds on M19, M22 · [Endpoint proof](../science/obstruction.md)

### M24 · How is spectral transport bounded?

Solve the commutator between opposite spectral blocks and integrate by parts. The estimate includes endpoint terms as well as an integral.

Builds on M10, M12 · [Relative transport](../science/transport.md)

### M25 · Why do relative edge changes matter?

Use the weighted path to express the derivative as an anticommutator. Opposite eigenvalue signs prevent extra inverse gaps in projector derivatives.

Builds on M24 · [Relative transport](../science/transport.md)

### M26 · Which time exponent survives?

Clip the bond-matched fields, bound the right inverse on the three stages and combine transport with the endpoint obstruction. Identify the unresolved polynomial factor.

Builds on M17, M23, M25 · [Relative transport](../science/transport.md)

### M27 · How many modes are actually slow?

Factor the matrix by columns at contrast two. Use the sine spectrum to sum inverse squares instead of assigning the least gap to every mode.

Builds on M07, M24 · [Linear schedule](../science/linear-time.md)

### M28 · Where should the schedule slow down?

Use the integrated projector estimate to choose the speed near one third. Check its normalization, acceleration cap and error for the entire spin string.

Builds on M11, M27 · [Linear schedule](../science/linear-time.md)

### M29 · Can preserving every classical optimum still harm the sweep?

Certify the dimer merge by a local energy comparison. Follow the geometric mean of the left bonds before and after the operation.

Builds on M16, M23, M26 · [Dimer example](../science/contraction.md)

### M30 · What does a twofold range buy?

Reconcile the sharp gap crossover, exponential time rate and linear-time protocol. State which methods require bond knowledge and why smoothness matters for the time converse.

Builds on M18, M26, M28, M29 · [Synthesis](../science/README.md)
