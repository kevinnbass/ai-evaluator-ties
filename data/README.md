# The data

## Tables (`tables/`)

Each row of the eight main tables has a stable `row_id`; its prefix names the table, and the hidden comments of the pages in this repository cite these ids. The roster of admitted organizations is keyed by `entity_key` instead.

| File | Prefix | What a row records |
|---|---|---|
| `entities.csv` | WEN | an organization, fund, lab or government body, with its names, aliases and identifiers |
| `funding_edges.csv` | WFN | money or in-kind support: a grant, award, payment, filed grant, recommendation, commitment or credits, or a search that found none |
| `equity_edges.csv` | WEQ | an investment: an investor named in a company, or in Anthropic |
| `government.csv` | WGV | a government contract, grant, agreement or named funding, or a register search |
| `lab_engagements.csv` | WLB | a tie between a frontier lab and an organization: testing, evaluation, red-teaming, model access, commissioned work, partnership, publication terms |
| `org_relations.csv` | WRL | a tie between two organizations of the map |
| `people_edges.csv` | WPE | a named person's documented role at an organization, from a public page; or a seat on a board, committee or trust |
| `policies.csv` | WPO | an organization's published policy or statement (independence, conflicts of interest, funding, publication), the accord's text, or a search that found none |
| `roster_admitted.csv` | | the organizations admitted to the map later, with the rows that admitted them |

Columns shared by the tables: `date` (the date the source states, or its tax period; a search or route-failure row may carry the date of the check, as its fact and note say), `evaluator_id` (the organization the row is about: for the organizations of the map, an `entity_key` of `entities.csv`; some leads and projects kept for reference use other identifiers), `conn_class` (the kind of tie, below), `subject`, `fact` (what the source states, in plain words), `amount_usd` (only where the source states an amount; never summed across records), `url` (the source), `quote_300` (the excerpt recorded from it; sometimes blank, and some run longer than 300 characters), `source_type`, `fetched_utc` (when it was read) and `note` (caveats, how a value was read, and corrections: a corrected row keeps its earlier text and a marker naming the correction). Some tables add their own columns (`person`, `org`, `role` for people; `investor`, `company`, `round` for investments; `payer`, `recipient`, `instrument`, `lot` for government records; `from_entity`, `to_entity`, `money_type` for money).

Three columns are added in this copy:

- `kind`: **evidence** (a reviewed row admitted as evidence; it need not itself state a tie, and `class` names the kind of tie it counts toward where one applies), **negative** (a search of the named sources found nothing, as of the date given; a bound, not proof of absence), **context** (a fact kept for reference that does not itself state a tie of the kind counted), **seed** (a row carried over from earlier work), **route failure** (a source that could not be read) or **n/a** (the kind of tie cannot apply, for a reason a document gives).
- `class`: the kind of tie the row counts toward (empty where none): K1 money from Coefficient Giving / Good Ventures; K2 from Jaan Tallinn / the Survival and Flourishing Fund; K3 from the Audacious Project; K4 from donor-advised funds and regrantors; K5 from conduits (funds and intermediaries); K6 an investor shared with Anthropic; K7 a direct engagement by Anthropic; K8 another frontier lab's money, access or documented direct relationship; K9 a person with a role on both sides; K10 a government contract, grant or agreement, or a record naming the government body as a funder.
- `drawn_in_figure_1`: whether a line or box of figure 1 cites the row.

The `note` column, and some `fact` cells, also record how each row was collected and checked, in the project's own shorthand: batch names, review and audit ids, plan entries, and the names of the project's working files and of the saved copies of sources (for example `census_text.py`, `primary/...`, or a timestamped file name). Those internal records are not published; the names are kept so the provenance stays readable, and they are not links. Absolute local paths, `file://` pointers, and the batch and review pointers were replaced by placeholders (`[saved copy]`, `[held local file: <name>]`, `[pack file]`, `[correction receipt]`); Email addresses, which some sources print for the people they name, are replaced by `[email address]`, and a grouped author address such as `{name1,name2}@university.edu` by `[email addresses]`. `SCRUB-LOG.csv` counts the cells changed, by table and column. No other value was changed. Paths that appear inside quoted public sources (a publisher's file path, a path printed in a published transcript) are left as quoted.

## Derived files (`derived/`)

- `figure1_elements.json`: every line and box of figure 1 (its kind, the two boxes it joins, its label as printed) and the rows it cites.
- `tie_vocabulary.csv` and `tie_tags.csv`: the closed vocabulary that labels figure 1's lines, and each line's tag per row, with the row's own words.
- `signatory_cells.csv`: figure 9's cells for the five signatories other than Anthropic, each with its status and rows.
- `board_seats.csv`: figure 10's seats, each with the rows that state it and the years the documents place it in.

## Reading the data

A row states what its source says, no more. Money types, years and currencies are never summed. A negative row is bounded by the sources and the date it names. People appear only in public roles, as their organizations' or their own public pages state them.
