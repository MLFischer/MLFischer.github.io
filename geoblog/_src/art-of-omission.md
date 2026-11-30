---
title: The art of omission
date: 2026-11-30
lang: en
pair: kunst-des-weglassens
lead: A proof checked by a machine need not be beautiful to be true. What does that mean for a data-driven geoscience whose analyses will soon be beyond anyone’s full grasp? A few thoughts on verification, interpretation and the art of omission.
draft: false
---

## Knowing before understanding

On 20 November 2026, the mathematician Levent Alpöge published a proof of the Riemann hypothesis. It was developed over six weeks in a back-and-forth with the AI system Claude. Unsurprisingly, perhaps, what caught my attention was less the news itself than the way the proof was checked. It exists as some 17 million lines of code in the proof language Lean, in which a computer checks every single inference. The very next day, the teams behind Lean and its mathematics library Mathlib declared that they had full confidence in the proof’s correctness.

For the first time, I really understood what this means. There is a mathematical language whose logical rigour can be checked by a machine. A proof written in it need be neither elegant nor beautiful to be correct. This proof is clearly neither, at least not yet: critics found nonsensical statements in Alpöge’s four-page summary. What convinces is, above all, the formalisation.

The next step belongs to us humans again: understanding the proof, simplifying it and perhaps one day making it beautiful. Even so, all the work that treated the hypothesis as an open question now faces a formally proven statement. We know something that we do not (yet) understand.

## What does our code prove?

What is our task in climate research when we work with data and code? Do we prove things with code? Do we consider our code checked because we understand every single step, while still building in errors and false assumptions along the way? Or because it has been tested and returns the expected results on synthetic data? But if code does exactly what we expect, does it confirm anything more than our own expectation?

Modelling has two terms for this question. Verification checks whether we are solving the equations right. Validation asks whether we are solving the right equations. In mathematics, both can largely be secured: for the Riemann proof, for example, it was checked separately whether the formalised statement really is the intended one. For models of natural systems, there is no such certainty. As early as 1994, Naomi Oreskes and colleagues argued that such models can never be definitively verified or validated, only confirmed, and even that only in part.

There are surely brilliant, highly complex methods that overlay as many climate datasets as possible and explain why this or that happens at a particular place: why, for instance, we suddenly find more or less potassium in the sediments of Chew Bahir in southern Ethiopia, where it is a measure of how dry it was. But hardly anyone will use such methods if their complexity yields answers that can be neither condensed nor communicated.

## The map as a model

As a geographer, I think of the map here. A map at a scale of 1:1 is complete, and therefore useless. Lewis Carroll and Jorge Luis Borges played this idea out in fiction. A good map is good because it leaves things out.

It selects, simplifies and condenses until a pattern becomes visible: something that was hidden in the abundance of data and in the complexity of the world. Cartography calls this generalisation – a craft with its own rules that deliberately sacrifices information in order to gain insight. Perhaps complex analyses need exactly that: a good map of themselves.

## Beauty as a tool

In mathematics, it is often the beauty of a proof that makes it accessible to the human mind. Chess is similar: it remains a beautiful game of the mind, even though computers overtook us long ago. The same could happen to scientific thinking. I have yet to find a genuine sense of aesthetics in any AI, and I consider it one of the essential bastions of human ability.

It is the same for me with programming. To me, beautiful code consists of a few logically structured commands that coherently bring forth something that was not visible before. Distilling complex analyses down to the essential steps of their reasoning could become a central scientific task of the future. That may take the form of formulas, or of a few lines of code that make the essence of an analysis and its logic visible.

Behind them, of course, there may be a self-contained, extensively tested and only partly traceable analysis. That does not release us from checking it. On the contrary: working out its central commands and relationships should become a fixed part of future methodological work.

## What follows

For teaching, this means that the handwriting of programming still has to be learned. The pyramid of scientific knowledge needs a complete foundation of zeros and ones. Students should keep walking the path themselves, from binary problems through syntax, loops and functions to linear and nested code.

Anyone working in the geosciences still does not need detailed knowledge of functional or object-oriented programming. But knowing that these concepts exist remains important. What matters more is understanding how the closed logic of an analysis can be checked. Here we geoscientists should keep drawing on methods from computer science and mathematics, rather than trusting that an AI agent’s audit will work as well as it possibly can.

We should expand and generalise our skills with synthetic, simplified experiments and systematic code checks. And we should seize the opportunity to carve out a scientific niche of our own: the verification, interpretation and distillation of complex analyses. Perhaps that is the neocartography of our time: not showing everything, but showing what matters.

## Sources {.sources}

- [Quanta Magazine: Update on Alpöge’s proof of the Riemann hypothesis](https://www.quantamagazine.org/update/169054/)
- [Lean FRO and Mathlib Initiative: Lean verification of the Riemann Hypothesis (21 November 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- [Science News: Math’s holy grail, the Riemann hypothesis, appears solved with AI’s help](https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai)
- Oreskes, N., Shrader-Frechette, K. and Belitz, K. (1994): Verification, validation, and confirmation of numerical models in the Earth sciences. *Science* 263, 641–646. [doi:10.1126/science.263.5147.641](https://doi.org/10.1126/science.263.5147.641)
