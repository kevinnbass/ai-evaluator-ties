# OpenAI paid for the math exam that grades OpenAI

![Two passages from Epoch AI's website of January 23, 2025, with the words "OpenAI, who provided both the necessary funding" and "Many contributors were unaware of these details," marked yellow. Below them 350 squares, one for each question of the exam: 135 corrected, 12 thrown out, 203 left as they were.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

FrontierMath is a math exam for AI. Epoch AI, a nonprofit, built it with more than 60 mathematicians and uses it to grade the models of the big AI companies. OpenAI paid for it, and many of those mathematicians weren't told. In June 2026 Epoch AI fixed or threw out 147 of its 350 questions over errors.

The payment has been public since December 2024. The audit is from 2026. The exam is still in use: Epoch AI's [benchmark data](https://epoch.ai/data/benchmark_data.zip) has a score for an OpenAI model released on December 21, 2026.

## Who paid, and who wasn't told

The first report on the exam came out on November 7, 2024. Four versions of it don't name OpenAI as a supporter. The fifth does. arXiv, the site where it stands, received it on December 20, 2024 at 03:27 UTC, which was still the evening of December 19 in America:

> "We gratefully acknowledge OpenAI for their support in creating the benchmark."

On December 20, 2024 OpenAI announced its model o3 and "claimed a 25.2% score" on an early version of the exam, in the words of Epoch AI.

A month later Tamay Besiroglu, a co-founder of Epoch AI, answered questions [on LessWrong](https://www.lesswrong.com/posts/cu2E8wgmbdZbqeWqb):

> "We made a mistake in not being more transparent about OpenAI's involvement."

> "Our contract specifically prevented us from disclosing information about the funding source and the fact that OpenAI has data access to much but not all of the dataset."

> "While we did communicate that we received lab funding to some mathematicians, we didn't do this systematically and did not name the lab we worked with."

On January 23, 2025 Epoch AI [set out the facts](https://epoch.ai/latest/openai-and-frontiermath):

> "After approaching several potential funders, we partnered with OpenAI, who provided both the necessary funding and technical expertise to develop the benchmark."

> "Our agreement did not prevent us from disclosing to our contributors that this work was sponsored by an AI company. Many contributors were unaware of these details, and our communication with them should have been more systematic and transparent."

Per the agreement it needed OpenAI's permission before it could name OpenAI in public. It asked before the announcement of November 2024 and got the permission before the announcement of o3.

## Who owns the questions

OpenAI ordered the 300 core questions and owns them. It has the questions and the solutions, except for some solutions that are held back. It ordered the 50 hardest questions, too, which were added in 2025, and has access to 30 of them ([Epoch AI's statement](https://epoch.ai/frontiermath/tiers-1-4/about)).

On training, Besiroglu wrote in January 2025: "we have a verbal agreement that these materials will not be used in model training."

## The errors

| Part of the exam | Questions before | Corrected | Thrown out | Questions after |
| --- | ---: | ---: | ---: | ---: |
| the 300 core questions (Tiers 1-3) | 300 | 123 | 5 | 295 |
| the 50 hardest questions (Tier 4) | 50 | 12 | 7 | 43 |
| **all** | **350** | **135** | **12** | **338** |

135 and 12 are 147, and 147 of 350 is 42%. Epoch AI prints the same share: an audit "addressed small but critical errors in 42% of problems in the original benchmark" ([The Epoch Brief, June 12, 2026](https://epochai.substack.com/p/the-epoch-brief-june-12-2026)). The counts stand in its [list of changes](https://epoch.ai/benchmarks/frontiermath-tier-4-v2).

The first report, in November 2024, had looked at 25 questions a second time and called a critical error rate of about 10% a reasonable estimate. The exam was much smaller then.

## What speaks against a big reading

1. **Epoch AI told all of this itself.** It named OpenAI in the report of December 2024, said that it made a mistake, and set out ownership and access in January 2025. [The press](https://the-decoder.com/openai-quietly-funded-independent-math-benchmark-before-setting-record-with-o3/) reported the payment then.
2. **Some mathematicians were told that an AI company paid,** though not which one.
3. **Some solutions are kept from OpenAI.** Besiroglu wrote that OpenAI "has also been fully supportive" of that. The set lets Epoch AI check whether a model does as well on questions whose solutions OpenAI doesn't have.
4. **Epoch AI may test any AI and publish the result.** "Epoch AI is free to conduct and publish evaluations of any models using the FrontierMath problem set commissioned by OpenAI."
5. **The errors hit the AIs of other companies, too.** "Model rankings on v2 are similar, but scores are higher across the board."
6. **OpenAI is reported to have flagged the errors.** One website says that OpenAI told Epoch AI it had found more errors than expected ([Nerd Level Tech](https://nerdleveltech.com/frontiermath-v2-benchmark-errors-explained)). Another says that OpenAI flagged suspiciously high scores ([AllFactsAI](https://allfacts.ai/facts/epoch-frontiermath-v2-audit-2026)). Epoch AI's [transparency page](https://epoch.ai/about/transparency) lists the "FrontierMath Data Audit" of 2026 under OpenAI, without a sum.
7. **OpenAI wasn't the only payer.** Nat Friedman funded a pilot. Coefficient Giving gave $70,000 for improvements in March 2025.
8. **Epoch AI fixed the errors in the open,** with a list of changes. The old version is still online.

## The tables

- [The sentences](tables/the_sentences.tsv)
- [The errors by part of the exam](tables/the_errors.tsv)
- [The first five versions of the report](tables/the_five_versions.tsv)

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved papers, `--papers FOLDER` finds every quotation in its paper and counts the errors and the first five versions again. [Addresses and file hashes](sources.tsv). The passages on the card are set in our type, and the yellow is ours.
