---
title: "How Fast Is the State of the Art Moving?"
description: "Three results that put progress in perspective, from AI-generated code at Coinbase to a new matrix multiplication bound and a synapse map of human brain tissue."
pubDate: 2026-12-07
draft: false
---

<div class="paper-kicker">Technology strategy · December 2026</div>

Software development is my field of study, and I can see how quickly it is changing in who writes the first draft of a patch. Progress in mathematics can be harder to picture until a proof takes a much larger step than the ones that came before it. In biology, the scale becomes clear when you ask how many connections researchers can actually trace in a tiny piece of tissue.

## Software development

**Coinbase reported in July 2026 that AI generated roughly 100% of the code it merged, up from 5.7% in the first quarter of 2025.** The share crossed 50% in the fourth quarter of 2025, and Coinbase says people still review all its code. [Coinbase’s engineering account](https://www.coinbase.com/en-gb/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding).

<figure class="fig">
<img src="/images/blog/state-of-the-art/software-development.svg" alt="Coinbase reported that AI generated 5.7% of its merged code in the first quarter of 2025, more than 50% in the fourth quarter of 2025, and roughly 100% by July 2026." width="660" height="390" loading="lazy" style="margin: 0" />
<figcaption>Shares reported by Coinbase. The Q4 2025 bar marks the threshold the company says it crossed. <a href="#software-development-sources">Software development sources</a>.</figcaption>
</figure>

Other firms describe a similar shift. Augment Code says AI was writing nearly all its new code by November 2025. Aithon Engineering says all of its merged code has been AI-generated since April 2026. In November 2026, Adaptive said coding agents were writing nearly all its code. These are company disclosures. In a separate survey of more than 15,000 professional developers, JetBrains found that about **22%** reported that agents generated over **80%** of their own work code. [Augment Code](https://www.augmentcode.com/blog/beyond-ai-coding-agents-how-we-built-augments-software-factory), [Aithon Engineering](https://www.aithon.ai/blog/100-percent-ai-written-code), [Adaptive R&D](https://build.adaptivesecurity.com/blog/coding-agents-at-adaptive/), [JetBrains developer survey](https://blog.jetbrains.com/research/2026/08/how-much-code-do-developers-really-let-agents-write/).

What stands out to me is how much of the job happens around the patch. The more often a tool can draft it, the more time engineers can spend describing the behavior they want, checking the result against the rest of the system, and deciding what to ship.

## Mathematics

**One 2026 paper lowered the matrix multiplication exponent bound by about 26 times as much as the drop between the published bounds of 1990 and 2024.** The exponent describes how the number of arithmetic operations can grow as square matrices get larger. Coppersmith and Winograd reported a bound of **2.376** in 1990. The 2024 bound was **2.371339**. An October 2026 preprint brought it to **2.25** over the complex numbers, and Amir Shpilka published a self-contained proof of the bound later that month. [1990 paper](https://research.ibm.com/publications/matrix-multiplication-via-arithmetic-progressions), [2024 paper](https://arxiv.org/abs/2404.16349v1), [October 2026 preprint](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf), [Shpilka’s proof](https://eccc.weizmann.ac.il/report/2026/281/).

<figure class="fig">
<img src="/images/blog/state-of-the-art/mathematics.svg" alt="Selected upper bounds on the matrix multiplication exponent were 2.376 in 1990, 2.371339 in April 2024, and 2.25 in October 2026. The jump in 2026 is much larger than the earlier decline." width="660" height="390" loading="lazy" style="margin: 0" />
<figcaption>Three published upper bounds on asymptotic arithmetic work. <a href="#mathematics-sources">Mathematics sources</a>.</figcaption>
</figure>

Matrix multiplication is used in applications from neural networks to scientific simulations. Whether the proof leads to faster software will depend on the algorithms people can build from it and their performance at the matrix sizes that real workloads use.

## Biology

**Researchers mapped about 150 million synapses in roughly one cubic millimeter of human brain tissue.** The sample came from one person’s temporal cortex. To reconstruct it, the team combined electron microscopy with software that stitched the images together and traced cells and connections. The resulting dataset comprised **1.4 petabytes**, about 1.4 million gigabytes. Synapses are the contact points through which neurons signal to other cells. [Shapson-Coe et al., *Science*, 2024](https://doi.org/10.1126/science.adk4858), [H01 dataset](https://research.google/pubs/a-connectomic-study-of-a-petascale-fragment-of-human-cerebral-cortex/).

<figure class="fig">
<img src="/images/blog/state-of-the-art/biology.svg" alt="A schematic cubic millimeter beside the approximate contents of the reconstructed human temporal cortex sample. The dataset contains 150 million synapses, 57,000 cells, and 1.4 petabytes of data." width="660" height="390" loading="lazy" style="margin: 0" />
<figcaption>The cube illustrates the approximate volume of the sample. The counts come from its reconstruction. <a href="#biology-sources">Biology sources</a>.</figcaption>
</figure>

This makes it possible to study the physical arrangement of connections in human tissue at the level of individual synapses. The dataset records the structure of a single sample, so questions about how those connections behave still call for other experiments. [Study and public dataset overview](https://research.google/blog/ten-years-of-neuroscience-at-google-yields-maps-of-human-brain/).

## References

### Software development sources

- Coinbase (July 2026). [Interviewing Engineers in the AI Era](https://www.coinbase.com/en-gb/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding).
- Aithon Engineering (August 2026). [How Aithon moved to 100% AI-generated merged code](https://www.aithon.ai/blog/100-percent-ai-written-code).
- JetBrains (August 2026). [Developer Ecosystem Survey analysis of agent-generated code](https://blog.jetbrains.com/research/2026/08/how-much-code-do-developers-really-let-agents-write/).
- Augment Code (September 2026). [How Augment built its software factory](https://www.augmentcode.com/blog/beyond-ai-coding-agents-how-we-built-augments-software-factory).
- Adaptive R&D (November 2026). [Coding agents at Adaptive](https://build.adaptivesecurity.com/blog/coding-agents-at-adaptive/).

### Mathematics sources

- Don Coppersmith and Shmuel Winograd (1990). [Matrix Multiplication via Arithmetic Progressions](https://research.ibm.com/publications/matrix-multiplication-via-arithmetic-progressions).
- Josh Alman et al. (2024 preprint). [More Asymmetry Yields Faster Matrix Multiplication](https://arxiv.org/abs/2404.16349v1).
- OpenAI (October 2026 preprint). [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf).
- Amir Shpilka (October 2026). [Exposition of OpenAI’s Matrix Multiplication in Exponent 9/4 (and an explicit algorithm)](https://eccc.weizmann.ac.il/report/2026/281/).

### Biology sources

- Alexander Shapson-Coe et al. (2024). [A Petavoxel Fragment of Human Cerebral Cortex Reconstructed at Nanoscale Resolution](https://doi.org/10.1126/science.adk4858).
- Google Research (2024). [H01 reconstruction, dataset, and interactive viewer](https://research.google/blog/ten-years-of-neuroscience-at-google-yields-maps-of-human-brain/).
