---
type: Domain Narrative
title: "Third Shadow · A field guide to the prime sculpture"
description: "Find 71, trace linked paths, measure zeta zeros and explore the mathematics behind the sculpture, with a research trail for October through December 2026."
tier: analysis
owner: shared
sensitivity: public-ok
tags: [number-theory, geometry, mathematical-art, 3d-printing, riemann, shtukas]
timestamp: "2026-12-26T01:35:12Z"
path: 3D_printing/third-shadow/FIELD-GUIDE.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/third-shadow/FIELD-GUIDE.md"
---
# Third Shadow · A field guide

[Print and assemble the parts](../README.md) · [Open the generator](build.py) · [Check the geometry](verify.py) · [Run the wave experiment](listen.py)

## Give someone the sculpture before you tell them its name

Start with the pointer at **64**. Ask them to find two things. Why does 49 have such a long white mark? And which way does the spiral turn?

Let them look from the side. Let them look down the opening. Then offer one hint.

> Find a two-digit prime whose digits, reversed, give the seventh prime.

The seventh prime is 17. Its reflection is **71**. Turn the foot until the diamond points at 71. Keep the printed 71 nearest you, center your eye above the crown and let light in from overhead. A second 71 should come into focus on the floor of the tower. Turn a few ticks away. What happened to it?

<details>
<summary>See the answer on the pocket model</summary>

<img src="images/decoder.jpg" width="440" alt="The aligned window and key reveal the number 71 in twenty-four white pixels.">

</details>

The earlier artwork, *Second Shadow · Echo*, put 71 at the center of an eclipse. A drawing of a four-dimensional construction had already passed through two stages of projection on its way to the screen. Here the third shadow is literal. One sheet of plastic blocks part of the light returning from another. The reader supplies the last moving part.

## 1 · How a number disappears

Lift the tower off the dial. The black floor has an ordinary **11 by 7** grid of 77 windows. Below it the dial has **77 white marks**, one for every window. Even the empty spaces in the digits have a white mark assigned to them.

The cells are 3.8 mm apart. For a lit pixel the mark sits on the center line. For a dark pixel it moves sideways 1.9 mm, alternating directions by row. At the correct angle 24 white marks appear and the other 53 hide under the black bars. Remove the mask and all 77 marks are still there.

That is a small physical experiment about comparing two descriptions. The information is in **which positions agree**. The two pocket parts use the same pitch, window dimensions, offsets and vertical gap as the tower. The pocket puzzle remains easier to illuminate.

**Try this.** Tilt your head while keeping the pointer fixed. The number fades because the two layers are separated in depth. A straight-on ray and an oblique ray can pass through the same window and land in different places. This is parallax. The 1.2 mm thickness of the mask also limits how far to the side you can see.

If it is hard to read, put the dial under diffuse overhead light, then move the rotor slightly within its 0.45 mm radial clearance. The white marks sit 0.6 mm below the moving plate in the nominal design. A warped floor or strings across the windows can spoil the effect. The digital check reads all 77 cells from horizontal cuts through the exported STLs. Real prints still need a light and fit test.

## 2 · A dial with three kinds of time

![The pointer and the scale from 49 through 80. The long marks have apricot tops.](images/dial.jpg)

The dial runs clockwise through the **198 integers from 2 to 199**. Each occupies the same angle, about 1.818°. Only selected numbers have labels. After 199 the scale jumps back to 2.

Every tick begins with a 2 mm stub. Measure the extra length toward the center. A prime adds 16 mm. A power of a single prime adds a fraction of that. A number with two or more distinct prime factors adds nothing.

| Find | Factorization | Extra length | What to look for |
|---|---|---:|---|
| 7 | 7 | 16 mm | A full Apricot mark |
| 49 | 7² | 8 mm | Half the extra length of 7 |
| 64 | 2⁶ | 2.67 mm | A sixth of a full signal |
| 71 | 71 | 16 mm | The only Apricot numeral |
| 80 | 2⁴ × 5 | 0 mm | A stub despite four factors of 2 |
| 125 | 5³ | 5.33 mm | A third of a full signal |

There are **46 full signals, 14 partial signals and 138 stubs**. The signal is the von Mangoldt function divided by the natural logarithm of the number. If $n=p^k$, the jump in the prime-power staircase is $\log p$. Its normalized size is

$$
\frac{\log p}{\log(p^k)}=\frac{1}{k}.
$$

**The longest silence.** Find 113 and follow the ticks toward 131. After 113 there are thirteen consecutive composite numbers. The next prime is 127, four positions before 131. Listen closely, though. There are two partial signals in that stretch, at $121=11^2$ and $125=5^3$. Even this long gap in the primes contains two prime powers.

## 3 · The dial and the tower keep different scales

At the white foot, the outer rib above the pointer is assigned to **2**, even when the pointer sits over 71. Count ribs clockwise in increasing prime order. The tower gives every prime an equal share of a circle. The dial gives every **integer** an equal share. The distinction is what lets the spacing of the primes become a texture.

The widths remember the missing numbers. Let $g$ be the difference between a prime and the preceding prime, starting with 1 as the reference for 2. Between the little beads the outside rib measures $2.95+0.17g$ mm radially and $2.36+0.085g$ mm tangentially, before the corner chamfers.

- The 73 rib follows 71 by two. Its nominal radial depth is 3.29 mm.
- The 127 rib follows 113 by fourteen. Its nominal radial depth is 5.33 mm. It is the thickest.
- The difference is easiest to see where the sky-blue ribs leave the white foot. Count **20** ribs including the first to reach 71, and **31** to reach 127.

**A second way to find the seven.** Sight along the top edge, a little off-axis. The two bulges have seven flutes. The design samples a seven-cycle cosine at 46 positions. Since 7 and 46 are coprime, each successive rib samples a different phase before the sequence closes. The sculptural choice of seven echoes the seventh prime in the opening clue.

## 4 · Pick two. Any two.

Trace a rib from the bottom to the top. It climbs the outer shell about **112.9°** around the axis. Its partner climbs the inner wall **247.1°** the other way. The top ends meet because their angles differ by exactly 360°. Follow the outside up and the inside **down** and you make one complete revolution.

At the same time you have gone once around a cross-section of the hollow shell. A path with these two windings is called a **(1,1) curve** on a torus. The sculpture stretches the torus vertically, pinches its waist and gives it flutes. The center paths remain disjoint. Each pair forms a Hopf link, like two links in a chain. Here every link passes through every other link.

$$
\binom{46}{2}=\frac{46\cdot45}{2}=1{,}035.
$$

The smaller *First Light* uses the eleven primes through 31. It has 55 linked pairs. Both prints fuse the ribs with latitude braces and shared rims. The link count belongs to the paths you can trace. The plastic itself forms a single rigid body per tower.

**Check the trick on paper.** Project just two loops onto a vertical plane. At each crossing record which strand is nearer and the directions in which the two strands travel. A crossing gets a sign according to its orientation. Half the signed sum is the linking number. Reversing one loop flips the sign. The magnitude stays one. [The verifier](verify.py) uses two different viewing directions and checks all 1,035 pairs. It also checks that the paths close. A flat diagram needs extra over-and-under information. The solid stores that information in depth.

### Where the fourth coordinate went

The wallpaper used the [Hopf map](https://mathworld.wolfram.com/HopfMap.html). Start with complex numbers $z_1,z_2$ satisfying $|z_1|^2+|z_2|^2=1$. Each complex number needs two real coordinates. One equation leaves a three-dimensional sphere $S^3$ in four-dimensional space.

Multiplying both numbers by the same $e^{it}$ traces a circle. Their ratio stays fixed, with the point at infinity included for a zero denominator. Different ratios label different circles. Stereographic projection lets us see the linking in three ordinary dimensions. The tower keeps the linking pattern and changes the circles into printable curves. Its radii and twist rates are design choices. It is neither a literal four-dimensional object nor a model of an exotic four-sphere.

## 5 · Twelve braces that double as a measuring instrument

Find the narrow Apricot waist. On the full tower its middle is **106 mm above the bottom of Orbit**, or 111.4 mm above the table when seated. There are six narrow braces above and six below, each continued on the inner shell. Measure to their centers from the waist.

| Pair | Positive zero height γ | Distance from waist | Lower and upper heights on Orbit |
|---|---:|---:|---:|
| 1 | 14.134725 | 30.73 mm | 75.27 and 136.73 mm |
| 2 | 21.022040 | 45.70 mm | 60.30 and 151.70 mm |
| 3 | 25.010858 | 54.37 mm | 51.63 and 160.37 mm |
| 4 | 30.424876 | 66.14 mm | 39.86 and 172.14 mm |
| 5 | 32.935062 | 71.60 mm | 34.40 and 177.60 mm |
| 6 | 37.586178 | 81.71 mm | 24.29 and 187.71 mm |

The first six positive [zeta-zero heights](https://www.lmfdb.org/zeros/zeta/) and their negatives set the brace positions by $z=106\pm200\gamma/92$. The center band is the origin of this scale. There is no zeta zero at that tick. The small tower keeps only the second pair, scaled to its shorter rise.

**A ruler challenge.** Measure the distance from the waist to the nearest brace. Multiply by 92 and divide by 200. You have estimated the imaginary part of the first nontrivial zero from a piece of plastic. The two closest braces on each side are numbers four and five.

### Why should those heights have anything to do with primes?

For real $s>1$, summing $n^{-s}$ over all positive integers gives the same result as multiplying $(1-p^{-s})^{-1}$ over all primes. Expand each factor as a geometric series. Every integer appears once because every integer has a unique prime factorization. This is the Euler product for the Riemann zeta function. Its continuation to complex inputs has zeros that tell us about the distribution of primes.

The Riemann hypothesis says that every nontrivial zero has real part $1/2$. A zero $\rho=1/2+i\gamma$ then contributes a term involving

$$
x^\rho=\sqrt{x}\left[\cos(\gamma\log x)+i\sin(\gamma\log x)\right].
$$

Distance on the tower becomes a frequency in the variable $\log x$. Conjugate zeros combine to give real waves. The [explicit formula](https://mathworld.wolfram.com/ExplicitFormula.html) connects those waves to the staircase that jumps at prime powers.

For an experiment, sum only the first $N$ positive heights with their negative partners. Sample between integers to stay off the jumps.

$$
\Psi_N(x)=x-\log(2\pi)-\tfrac12\log(1-x^{-2})
-2\operatorname{Re}\sum_{j=1}^N\frac{x^{1/2+i\gamma_j}}{1/2+i\gamma_j}.
$$

Subtract the value at $n-1/2$ from the value at $n+1/2$ and divide by $\log n$. The resulting number estimates the extra tick length in units of a full signal.

| Integer | 6 pairs on the tower | 4,096 pairs | Exact target |
|---|---:|---:|---:|
| 7 | 1.1401 | 1.0003 | 1 |
| 49 | 0.2863 | 0.5076 | 1/2 |
| 71 | 0.3522 | 0.9949 | 1 |
| 80 | 0.1997 | −0.0116 | 0 |
| 125 | 0.1681 | 0.3256 | 1/3 |

I reran both sums. Use 0.75 as a cutoff, halfway between a prime and a square of a prime. Six pairs give **40 wrong answers** among the 198 positions, including 71. With 4,096 pairs all 198 agree with direct factorization. The slight negative reading at 80 is truncation error. This finite experiment cannot establish a theorem about infinitely many zeros. The physical dial uses exact factorization so the shorter demonstration can be checked against it.

Run `python listen.py` in the [project environment](../README.md#make-a-variation-together) to calculate the six-pair estimates. For the longer experiment, save the [LMFDB table](https://www.lmfdb.org/zeros/zeta/list?N=1&limit=4096) as a two-column plain-text file containing index and height, then run `python listen.py zeros.txt`. The larger run here used a previously saved copy of those public ordinates. The code only reads local data.

## 6 · What an absolute shtuka might explain

**Try making the same move in two different worlds.** Compute $(1+1)^5$ and $1^5+1^5$. The answers are 32 and 2. They agree modulo 5. Now try the same test with exponent 7 and work modulo 7. The answers are 128 and 2, again equal after taking remainders.

For a prime $p$, all the middle coefficients in the binomial expansion of $(x+y)^p$ are divisible by $p$. Over a field of characteristic $p$, raising to the $p$th power preserves addition as well as multiplication. This is Frobenius. Over an extension field it can move points while leaving exactly the elements of the prime field fixed.

That last sentence turns counting into geometry. Draw the graph of an operation in one copy of a space times another. Draw the diagonal, where the two coordinates agree. Intersections of graph and diagonal are fixed points. For example, in an algebraic closure of the field with five elements, the curves $y=x$ and $y=x^5$ meet precisely at the five elements of the prime field. Frobenius makes it possible to ask geometric questions about arithmetic.

### Why mathematicians want a second copy of the integers

A classical shtuka over a curve over a finite field involves a vector bundle, its Frobenius transform and a comparison between them away from selected points. At those points, traditionally called *legs*, the comparison can change in a controlled way. Think of a bundle as attaching a vector space to each point with rules for how neighboring descriptions fit together. [These introductory notes](https://math.mit.edu/~sdlh/notes/shtukas_intro.pdf) give the actual construction.

The integers have a geometric avatar, $\mathrm{Spec}(\mathbb Z)$. Its closed points correspond to primes. It is tempting to put two copies next to one another and draw a diagonal again. The naive product over the integers collapses. The relevant ring is

$$
\mathbb Z\otimes_{\mathbb Z}\mathbb Z\cong\mathbb Z.
$$

Multiplication sends $a\otimes b$ to $ab$. The reverse map sends $n$ to $n\otimes1$. The tensor relation lets you slide $b$ across the sign, so $a\otimes b=ab\otimes1$. Two apparent coordinates bought us only one. Moreover, a single operation of raising to a fixed prime power cannot play the same role across every characteristic.

**Try the obstruction with the pocket model.** Keep the tabs together and spin both pieces. Their agreement never changes. Hold one still and rotate the other. Now you have a relative coordinate. The tower gives you this freedom mechanically. Finding a mathematically useful space with the right kinds of comparison, motion and differentiation in arithmetic is vastly harder.

An *absolute shtuka*, in the sense discussed by Peter Scholze, would live over an appropriate arithmetic version of this geometry. In discussing Diophantine applications he particularly emphasized the underlying space and the possibility of defining differentials there. A differential lets you ask how something changes infinitesimally. The moving masks illustrate a question about comparison. The marks are ordinary pixels, the rotation is a rigid motion, and neither implements Frobenius or constructs an absolute shtuka. [Scholze's own explanation and December updates](https://mathoverflow.net/a/519575)

### A singularity you can reason about with your hands

Imagine squeezing the whole middle opening to one point. Many directions of approach would meet there. An ideal double cone has a singularity at its tip. A useful geometric idea is to keep track of the directions that got lost. In the blow-up of a plane at the origin, for instance, the origin is replaced by a projective line of directions.

The tower deliberately preserves an opening. Look down it and follow two ribs that seem to collide from the side. Depth separates them. This is an analogy for recovering information lost in a picture. The smooth waist is an artistic choice, and the crossing in the side view is a projection effect. Neither is an algebraic resolution of singularities.

## 7 · What changed in the last three months of 2026?

*Research cutoff for this edition is December 25, 2026. This is a selection of developments connected to the object. The links distinguish manuscripts, formal statements and independent checks. I read the published records and did not rebuild the Lean proofs.*

### October · How close could a zero get?

- **October 5–12.** Compare the line of real part 1 with the critical line at ½. October work pushed a region known to contain no zeros a fixed distance into that strip. In version 2 of their October paper Dean Cureton and Jesse Thorner gave the bound $\operatorname{Re}(s)>31/32$ for Dedekind zeta functions of number fields. This is a strip 1/32 of a unit wide to the left of 1. Reaching the halfway line requires covering sixteen times that width. The number field formulation includes the ordinary Riemann zeta function. [Cureton and Thorner, October 12](https://hexagonmath.org/2610.00200) · [Andrew Sutherland's illustrated timeline, slide 6](https://math.mit.edu/~drew/RHextended.pdf#page=6)
- **October 7 and 26.** The same release history records both a withdrawal of three related manuscripts after a sign error and a later announcement on local smoothing of waves with consequences for Kakeya problems. The latter ask how small a set can be while containing a unit segment in every direction. Look through the sculpture from two directions to get a feeling for how misleading one projection can be. The tower is not a Kakeya set. [October release and correction history](https://github.com/openai/math/blob/main/history.md#october-26-2026)

### November · A line and a proof

- **November 20–25.** Levent Alpöge announced a Lean proof of the Riemann hypothesis and a generalization to Dirichlet L-functions. Andrew Sutherland reports a successful rebuild, kernel replays, independent checkers and matches to the challenge statements. His record also links to the shorter November 25 proof. For the ordinary zeta function, the conclusion places every nontrivial zero on the line of real part ½. The twelve blue latitudes display only the first six pairs. [MIT verification files for the November proof](https://math.mit.edu/~drew/grh/)
- **November 24.** A separate development used geometry to study tensors, including questions about the cost of matrix multiplication and finite Fourier transforms. A tensor can encode a multilinear operation. The authors later described how their geometric approach led to arithmetic tensor geometry and results on transcendence. That historical connection is especially interesting because a tensor product also appears in the simple obstruction above. The shared word alone establishes no equivalence between the programs. [November 24 manuscripts](https://github.com/openai/math/blob/main/history.md#november-24-2026) · [December 12 account of the connection](https://github.com/openai/math/blob/main/history.md#december-12-2026)

### December · Which kind of geometry?

| Date | Development and evidence | Something to try |
|---|---|---|
| Dec 4–8 | Two formal developments give counterexamples to the **smooth four-dimensional Poincaré conjecture**. Sutherland's team checked the proofs and compared the formulations. A space can have the topology of a four-sphere yet a different smooth structure. [Verification and statement comparisons](https://math.mit.edu/~drew/exotic4sphere/) | Separate the linking pattern from the curvature of each rib. Changing one does not necessarily change the other. The Hopf picture lives on a three-sphere. |
| Dec 6–8 | Bhargav Bhatt and János Kollár reported compiling an anonymous Lean development on resolution and semistable reduction in positive and mixed characteristic. They explicitly cautioned about correspondence with explanatory PDFs. [Project and caveats](https://www.math.ias.edu/~bhatt/resolutions/index.html) | Look at a crossing edge-on, then change the viewing direction. Ask which information disappeared in the projection. |
| Dec 7–16 | Alpöge announced 41 statements. Proof archives arrived December 12. Independent checks passed on the readable edition, with the edits and checks documented. Scholze's December 14 update says Alpöge told him the shtuka definition was absent. [41-statement audit](https://math.mit.edu/~drew/alpoge-anon-claude/) · [Scholze's clarification](https://mathoverflow.net/a/519575) | Hold the two puzzle parts together, then let them move independently. Distinguish the results of a comparison from a theory explaining why it works. |
| Dec 12–15 | The arithmetic tensor program released results including effective **abc**, Vojta-type bounds and Schanuel's conjecture. Sutherland's logs give the checked statements. The Schanuel log also reports one out-of-memory supplementary replay. [abc](https://math.mit.edu/~drew/abc/) · [Vojta](https://math.mit.edu/~drew/vojta/) · [Schanuel](https://math.mit.edu/~drew/schanuel/) | Try $1+8=9$. The product 72 has only two distinct prime factors, 2 and 3. Multiplying them once gives 6. The abc question concerns how large a sum can be relative to that distinct-prime product. |
| Dec 12 and 24 | Another formal route addressed the extended Riemann hypothesis for Dedekind zeta functions. The MIT record describes an isolated December 24 rebuild with matching exports and all 16 repeat checks passing. [Extended RH report](https://math.mit.edu/~drew/erh/) | Imagine October's thin strip expanding to the critical line. The ordinary zeta function is the rational-number-field case. |
| Dec 19–24 | An elliptic-curve milestone connects the order of vanishing of an L-function at 1 to the rank of the group of rational points. That is the **rank part** of Birch and Swinnerton-Dyer over the rationals. The general leading-coefficient formula is a stronger claim. [Manuscript scope](https://github.com/openai/math/blob/main/history.md#december-19-2026) · [Independent checks](https://math.mit.edu/~drew/openai-bsd/) | Two ways to describe the same quantity can look very different. Here analytic vanishing measures an algebraic rank. |
| Dec 21 | Lucas Duchet-Annez posted a preprint on generalized absolute shtukas, including how marked points can come together. This is a related proposed construction. I found no basis for identifying it with the unreleased definition discussed above. [Preprint and abstract](https://hexagonmath.org/2612.05608v1) | Bring the tabs into alignment and distinguish the two pieces even when their marks coincide. |

**What does “solved” mean here?** The cited verification records support saying that the Riemann hypothesis has machine-checked formal proofs. A proof checker tests a precise formal statement and the deductions leading to it. Matching that statement to the mathematical question, understanding the argument and explaining it to another person are separate tasks. A prize decision is also separate. The checked theorems give us no license to say that a particular absolute shtuka was constructed or used to obtain them.

## 8 · Make the next one your own

1. **Hide a message.** Replace the seven strings in `SEVEN_ONE` in [build.py](build.py). Keep each row 11 characters wide and use only 0 and 1. Sketch two five-column letters with one blank column between them. Rebuild both `trial` pieces first. The lower key changes the message. The regular upper window can be reused.
2. **Find a new silhouette.** In `rails`, replace the 7 in the flute cosine with 5 or 9. Both are coprime to 46. Try 23 on screen and predict what the sampled cosine will do with the current starting phase. Since the first angle is $-\pi/2$, all 46 samples then land at cosine zeros. The fluting vanishes.
3. **Challenge the link test.** Before changing the twist, predict where the two arms of a path will meet. Their angular difference at the crown has to be a whole number of turns. A non-integer change breaks closure. Run [verify.py](verify.py) and let the test catch it before you print.
4. **Keep a print diary.** Record spool type, first-layer quality, play at the rim, how much light the decoder needs and how the bridges look. A photograph from directly above and one from the side can answer different questions about the same print.

The best question to leave someone with is this one. **If you saw the number only when two things lined up, where was it before you turned the dial?**
