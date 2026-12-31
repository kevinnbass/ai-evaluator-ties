# Who could audit the AI labs?

On 29 September 2026, Google, Anthropic, Meta, OpenAI, xAI and Nvidia signed the White House Accord on Super Intelligence. Its safety promise rests on each company partnering with an "independent external auditor or evaluator" that the company picks itself; the accord defines no test of independence. This repository maps the field they would pick from: 43 organizations (37 evaluator candidates, three government bodies and three adjacent organizations) and their documented ties to the six signatories and to the funders and investors around Anthropic.

**A tie is a fact about the field, not a finding about any evaluation.** Nothing here shows that any evaluation was influenced. Where a search found nothing, the record says which sources were read and when; for some organizations the records that could show a tie are not published.

## Browse

- [`index.html`](index.html): the index of every image, with previews, what each shows and how to read it, and a table to find any organization. Download the repository and open it in a browser, or turn on GitHub Pages for this repository (Settings, Pages, deploy from the `main` branch) to browse it at `https://kevinnbass.github.io/ai-evaluator-ties/`.
- [`INDEX.md`](INDEX.md): the same index as text.
- Full-size PNGs and the 8k PNGs of the views are in the release [`v1.0`](https://github.com/kevinnbass/ai-evaluator-ties/releases/tag/v1.0), one file per image and as two zips; the index links to each.

## The ten main figures

| # | File | Headline, as printed |
|---|---|---|
| 1 | [`ev1-field`](ev1-field.jpg) | 43 drawn organizations (37 evaluator candidates, 3 adjacent, 3 government bodies): 36 with a funding, conduit, shared-investor or personnel tie, 3 whose only tie in the eight isolation-set classes is to Anthropic itself, 0 isolated in those classes, 4 with no tie found and classes not public |
| 2 | [`ev2-matrix`](ev2-matrix.jpg) | 43 drawn organizations (37 evaluator candidates, 3 adjacent, 3 government bodies) by ten kinds of tie: 36 have a funding, conduit, shared-investor or personnel tie, 3 have their only tie in the eight isolation-set classes to Anthropic itself, 0 isolated in those classes, 4 have no tie found and classes not public |
| 3 | [`ev3-shared-investors`](ev3-shared-investors.jpg) | 27 investors are documented both in a drawn organization and as investors in Anthropic; 9 company-type drawn organizations share at least one |
| 4 | [`ev4-people`](ev4-people.jpg) | 54 people are documented with a role at a drawn organization and a role at Anthropic or Coefficient Giving: 75 person-and-organization lines across 24 drawn organizations |
| 5 | [`ev5-government`](ev5-government.jpg) | 24 drawn organizations have held a contract, grant or agreement with, or name as a funder, one of three government bodies |
| 6 | [`ev6-isolated`](ev6-isolated.jpg) | The eight isolation-set classes: 0 isolated organizations, 4 with no tie found, and 3 whose only such tie is to Anthropic itself; 7 have classes not public |
| 7 | [`ev7-findings-and-funding`](ev7-findings-and-funding.jpg) | 58 published findings about named labs' models, and 8 developer ratings or methodology statements, by 21 drawn organizations, beside each one's dated funding: a sequence, not an attribution |
| 8 | [`ev8-tiers`](ev8-tiers.jpg) | Ranked by entanglement with Anthropic: 21 drawn organizations are tied to it through three or four separate channels, 5 through none |
| 9 | [`ev9-who-could-audit`](ev9-who-could-audit.jpg) | 27 of the 43 drawn organizations have documented ties to at least four of the six companies that signed the accord; 8 to all six, 4 to none |
| 10 | [`ev10-boards`](ev10-boards.jpg) | 45 people have held seats on the boards, safety committee and trust that oversee OpenAI and Anthropic, in the documents read; 8 have a documented role at a drawn organization and 4 a stated role at Coefficient Giving / Open Philanthropy |

177 pages in all: the ten figures and 167 views of figure 1 in `social/`. Every view is drawn by figure 1's own code. Most show only some of its lines, in three ways: by where (the whole figure, a 12-part thread, and a 29-part thread with one to a few organizations per page), by kind of line (money, deals, people), and by source (one page for each of the six signatories, and one for each funder and conduit), and each signatory's page again by kind of line (its deals, people and money, three pages each); the pages for the five signatories other than Anthropic also add the documented people lines for that signatory, which figure 1 does not draw, and Anthropic's money page adds the money into the 43 organizations from the funders tied to Anthropic that figure 8 counts in its Money channel (Coefficient Giving / Good Ventures, Jaan Tallinn / SFF, Macroscopic Ventures and the FMF AI Safety Fund). Each page comes as `.html` (the page itself; every line and box carries the ids of the rows behind it in a hidden comment) and `.jpg`; the `.png` and `-8k.png` files are in the release.

## Single findings

- [The report card for AI is a joke.](figures/openai_paid_for_the_math_exam_that_grades_openai/) · OpenAI paid for FrontierMath, a math exam on which the nonprofit Epoch AI grades OpenAI's models and those of its rivals. Many of the mathematicians behind it weren't told, Epoch AI said in January 2025. In June 2026 it corrected 135 of the 350 questions and removed 12 over errors. The sentences of Epoch AI and its co-founder, the errors by part of the exam, and the first five versions of the report, of which the fifth is the first to thank OpenAI for its support. What speaks against a big reading: Epoch AI told the payment itself, some mathematicians knew that an AI company paid, some solutions are kept from OpenAI, the ranking stayed similar after the fix, OpenAI is reported to have flagged the errors, and it wasn't the only payer.
- [A danger warning became an argument for valuing Anthropic above $3.4 trillion](figures/a_danger_warning_became_an_argument_for_valuing_anthropic_above_3_4_trillion/) · On November 5, 2026 METR warned that Anthropic's AI could start to speed up its own progress. Within a week Morningstar cited the finding where it explains how the company could be worth more than its main estimate of $1.7 trillion, and even more than $3.4 trillion. The two papers side by side, the three estimates and the price, and the two passages of Anthropic's prospectus. What speaks against a big reading: Morningstar sees the danger, too, and says it could push the value in both directions, its high estimate rests mostly on other things, the shares were sold below its main estimate, METR took no pay for the review, and no paper says what the review did to the price.
- [New York City's $25,000 AI bill has no exception for one-person companies.](figures/new_york_citys_25000_ai_bill_has_no_exception_for_one_person_companies/) · Int 1100-2026, an AI bill in New York City's Council, would fine whoever sells or deploys an AI model that no outsider has checked $25,000 per instance, and it has no exception by size. The words of the bill, of the owner of a one-person company whose software reposts lost-animal notices, of the city's technology office and of two companies that check AI and back the bill. What speaks against a big reading: it isn't law and had no vote, the maker of the AI hires the checker, so a small user may owe nothing, the bill doesn't define who deploys, and the owner backs safeguards.
- [60 stories cite this AI tester. 55 don't say who pays it.](figures/60_stories_on_ai_tests_55_dont_say_who_pays_the_tester/) · 60 news stories and columns from 21 outlets, January 2025 to December 29, 2026, that report a finding of METR, the nonprofit in Berkeley that tests the big AI models, read from start to end. 45 call METR or its work independent or nonprofit. 55 don't name a funder, say what its funders own, or say that it gets free AI; four of the 55 say that it takes no pay or no lab money. METR's own About page names 17 givers and the free tokens, its report of November 5, 2026 says that they incentivize a cordial relationship with AI companies, and Fortune printed its estimate of $100 million for one job inside Anthropic. What speaks against a big reading: METR prints all of it itself and says that its funders have no say, nine more stories about METR do talk about its money, 81 addresses couldn't be read, and nothing shows that money changed a test.
- [36 of 43 possible AI inspectors have ties to Anthropic.](figures/36_of_43_possible_ai_inspectors_have_ties_to_anthropic/) · Illinois's SB 315 makes a large AI company hire an outside auditor every year from 2028. Anthropic writes that it worked with lawmakers to strengthen and pass it. From December 3 to 16, 2026 four bills came in that go the same way, in New Jersey, California, the House and the Senate. All five want the inspectors to be independent. Of the 43 possible auditors in this repository 36 have a documented tie to Anthropic, 36 to Google and 31 to OpenAI. For some the tie is the testing itself, and nothing here shows that a test was influenced.
- [Anthropic will pay Accenture to check if its AI is safe. Accenture is its business partner, with a joint product around Anthropic's AI. Whoever checks a company's books can't have a tie like that](figures/the_checker_that_anthropic_will_pay_is_its_business_partner/) · Anthropic's pages of December 2025 and September 2026 side by side, the SEC's rule for auditors in its own words, what Anthropic wrote about checkers that a company picks and pays, and what speaks for it: both were announced in public, it wants rules on conflicts, and METR wasn't paid for its last report.
- [One of Anthropic's first investors has also put money into two companies that have tested Claude](figures/investors_in_anthropic_and_in_its_testers/) · Macroscopic Ventures, a Swiss nonprofit, lists Anthropic, Apollo Research and Gray Swan as its investments. Beside it the paper on "regulatory markets" by Gillian Hadfield and Jack Clark, a co-founder of Anthropic, with its drawing of testers, fees and investors, and the essay of June 2026 that links to it. Nothing on it shows that a test was influenced.
- [The people who moved between Anthropic, OpenAI and the government office that tests their AI](figures/who_tests_the_ai_companies/) · Dario Amodei's sentence of November 2026 on an agency "such as CAISSI", and the posts of Elizabeth Kelly, Paul Christiano and Collin Burns at that office and at Anthropic, each with its dates and its page. Nothing on it shows that a test was influenced.

## Data

`data/tables/` holds 22,650 rows across eight tables, and a roster of admitted organizations (entities 313, equity_edges 1,387, funding_edges 6,249, government 1,844, lab_engagements 2,627, org_relations 221, people_edges 9,291, policies 718, roster_admitted 20). By kind: 9,542 context, 7,625 negative, 4,238 evidence, 689 route failure, 503 seed, 53 n/a. Figure 1's lines and boxes cite 2,236 of them. Every evidence row a figure draws, or the project's own write-up cites, has been checked against a saved copy of its source document by an independent audit: 2,635 of 2,635. Rows carry their source URL, the date the source was read and a quoted excerpt where these were recorded; some of these fields are blank. See [`data/README.md`](data/README.md) for the columns, the kinds of row and the kinds of tie.

## How it was built

Rows were collected from public sources (organizations' own pages, tax returns, government contract registers, company announcements, archived web captures and the press) by AI research agents, each row with a saved copy of its source. Separate agents reviewed each new batch of rows against those saved copies before it was added; rows carried over from earlier work were checked later by the audits. Independent automated audits then checked every row the figures draw, every figure element by element, and every count and claim. A correction never overwrites: the earlier row is archived and the correction noted on the row. Searches that found nothing are recorded as negative rows, bounded by the sources and dates they name. Sources were read through mid-October 2026; the signatory columns of figure 9 are as of 9 October 2026.

## Licence

[CC BY 4.0](LICENSE): reuse the figures and data with credit. The quotations in the data (`quote_300`) are short excerpts from their publishers, kept so each row can be checked against its source.

## Corrections

Open an issue naming the `row_id` and the source.

### One investor under two names (added 24 December 2026)

Ten rows (WEN140 in `entities.csv`; WEQ343, WEQ450 and WEQ485 to WEQ491 in `equity_edges.csv`) had notes that kept the Center for Emerging Risk Research and Macroscopic Ventures apart. They are one association. The Swiss Official Gazette of Commerce prints both changes of its name under the number CHE-455.562.321: Polaris Ventures on 1 September 2022 (HR02-1005552303) and Macroscopic Ventures on 26 March 2025 (HR02-1006292007). The old words stay in the notes and the correction stands behind them. No figure and no count changes.

### Two entries on the people pages rest on a publication credit (added 22 December 2026)

The people pages count a person when the documents name that person at the organization or on one of its publications, and at the company. [Figure 4](ev4-people.jpg) is stricter: it draws a person only when the documents held under that organization state both roles. That is why the page [`social/ev9-auditor-anthropic-people`](social/ev9-auditor-anthropic-people.jpg) counts 30 of the 43 organizations and figure 4 counts 24, although figure 4 also takes roles at Coefficient Giving.

An AI model, Claude, read the evidence rows behind all 30 on 22 December 2026. For the statement "somebody there has also had a role at Anthropic":

| Organizations | Count | What the documents show |
|---|---|---|
| The 24 in figure 4 | 24 | a role at the organization and a role at Anthropic, trustees, advisers, fellows and residents included |
| Gray Swan AI, Hugging Face, LMArena, Princeton Holistic Agent Leaderboard | 4 | both roles, in separate documents; at LMArena and Princeton the person is a listed contributor |
| OpenMined | 0 | four Anthropic staff signed a joint blog post with OpenMined on 12 December 2024 (rows WPE8756 to WPE8759); no role at OpenMined is stated |
| SecureBio | 0 | one person from Anthropic is credited with work on the refusal policy of a SecureBio paper (row WPE7622); no role at SecureBio is stated |

So 28 organizations carry that statement, 24 of them by figure 4's rule. For OpenMined and SecureBio this note replaces what the people page prints. Neither figure is redrawn.

The same rows were looked for on the pages of the other five companies. One was found: on xAI's people page SecureBio stands only for a person from xAI who assembled the same policy (row WPE7621), so 7 organizations and not 8 share a person with xAI. None was found for Google, OpenAI, Meta or Nvidia. This second search went by the role column of `data/tables/people_edges.csv`, and the model read only the rows it found.

The counts of all documented ties do not change. OpenMined is also tied to Anthropic by the joint pilot, and SecureBio to Anthropic by evaluations and reviews of its risk reports and to xAI by the work that xAI's risk framework names (rows WLB1844, WLB0046, WLB0067, WLB0408).
