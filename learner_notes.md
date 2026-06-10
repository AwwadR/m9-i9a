# Integration 9A — Query Suite Notes

---

## Q1 — Authors at NeurIPS

**Intent:** Find all authors who have published at least one paper in the NeurIPS venue.

**Result:** 17 authors returned.

First 5 rows:

* author000
* author001
* author100
* author004
* author111

---

## Q2 — Papers per topic

**Intent:** Measure research activity by counting how many papers are associated with each topic.

**Result:** 24 topics returned.

First 5 rows:

| Topic                     | Paper Count |
| ------------------------- | ----------- |
| topic_vision-transformers | 8           |
| topic_language-models     | 6           |
| topic_knowledge-graphs    | 5           |
| topic_self-supervised     | 5           |
| topic_multimodal          | 5           |

---

## Q3 — Canonical coauthor pairs

**Intent:** Identify unique collaboration relationships between authors while avoiding duplicate author-pair permutations.

**Result:** 215 coauthor pairs returned.

First 5 rows:

| Author A  | Author B  |
| --------- | --------- |
| author000 | author001 |
| author000 | author100 |
| author000 | author004 |
| author000 | author111 |
| author000 | author039 |

---

## Q4 — Papers and DOIs

**Intent:** List all papers and their DOI values when available while still including papers that do not have a DOI.

**Result:** 80 papers returned.

First 5 rows:

| Paper    | DOI          |
| -------- | ------------ |
| paper000 | 10.1000/p000 |
| paper001 | Unbound      |
| paper002 | Unbound      |
| paper003 | 10.1000/p003 |
| paper004 | Unbound      |

---

## Q5 — Prolific authors (ASK)

**Intent:** Determine whether the dataset contains at least one author who has published more than 10 papers.

**Result:** TRUE

---

## Q6 — 2023 papers with authors (CONSTRUCT)

**Intent:** Build a graph containing author relationships for papers published during 2023.

**Result:** 31 triples emitted.

First 5 constructed triples:

1. (paper059, authoredBy, author035)
2. (paper012, authoredBy, author000)
3. (paper004, authoredBy, author100)
4. (paper034, authoredBy, author062)
5. (paper008, authoredBy, author001)

---

## Q7 — Top 5 most-cited

**Intent:** Identify the most influential papers by ranking them according to citation count.

**Result:** Top 5 papers by citation count.

| Paper    | Citation Count |
| -------- | -------------- |
| paper063 | 485            |
| paper043 | 475            |
| paper004 | 473            |
| paper007 | 470            |
| paper048 | 470            |

---

## Q8 — "Hinton" via SKOS

**Intent:** Find authors whose name matches "Hinton" through either a SKOS preferred label or alternative label.

**Result:** 2 matching authors.

| Author URI | Matched Label |
| ---------- | ------------- |
| author000  | Hinton        |
| author007  | Hinton        |
