from rdflib import Graph

# Load the dataset
g = Graph()
g.parse("data/publications.ttl", format="turtle")

# Common prefixes
PREFIXES = """
PREFIX : <http://aispire.example.org/publications/>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
"""

# ----------------------------
# Q1
# ----------------------------
q1 = PREFIXES + """
SELECT DISTINCT ?author
WHERE {
    ?paper :authoredBy ?author ;
           :publishedIn :NeurIPS .
}
"""

# ----------------------------
# Q2
# ----------------------------
q2 = PREFIXES + """
SELECT ?topic (COUNT(?paper) AS ?n)
WHERE {
    ?paper :topic ?topic .
}
GROUP BY ?topic
ORDER BY DESC(?n)
"""

# ----------------------------
# Q3
# ----------------------------
q3 = PREFIXES + """
SELECT DISTINCT ?a ?b
WHERE {
    ?paper :authoredBy ?a ;
           :authoredBy ?b .

    FILTER(?a != ?b)
    FILTER(str(?a) < str(?b))
}
"""

# ----------------------------
# Q4
# ----------------------------
q4 = PREFIXES + """
SELECT ?paper ?doi
WHERE {
    ?paper a :Paper .

    OPTIONAL {
        ?paper :doi ?doi .
    }
}
"""

# ----------------------------
# Q5
# ----------------------------
q5 = PREFIXES + """
ASK {
    {
        SELECT ?author
        WHERE {
            ?p :authoredBy ?author .
        }
        GROUP BY ?author
        HAVING (COUNT(?p) > 10)
    }
}
"""

# ----------------------------
# Q6
# ----------------------------
q6 = PREFIXES + """
CONSTRUCT {
    ?paper :authoredBy ?author .
}
WHERE {
    ?paper :year 2023 ;
           :authoredBy ?author .
}
"""

# ----------------------------
# Q7
# ----------------------------
q7 = PREFIXES + """
SELECT ?paper ?cc
WHERE {
    ?paper :citationCount ?cc .
}
ORDER BY DESC(?cc)
LIMIT 5
"""

# ----------------------------
# Q8
# ----------------------------
q8 = PREFIXES + """
SELECT DISTINCT ?author
WHERE {
    ?author ?label "Hinton" .

    FILTER(
        ?label = skos:prefLabel ||
        ?label = skos:altLabel
    )
}
"""

queries = [
    ("Q1 - Authors at NeurIPS", q1),
    ("Q2 - Papers per Topic", q2),
    ("Q3 - Canonical Coauthor Pairs", q3),
    ("Q4 - Papers and DOIs", q4),
    ("Q5 - Prolific Authors ASK", q5),
    ("Q6 - 2023 Papers CONSTRUCT", q6),
    ("Q7 - Top 5 Most-Cited Papers", q7),
    ("Q8 - Hinton via SKOS Labels", q8),
]

for name, query in queries:
    print("\n" + "=" * 80)
    print(name)
    print("=" * 80)

    try:
        result = g.query(query)

        # ASK query
        if result.type == "ASK":
            print("Boolean Result:")
            print(bool(result))

        # CONSTRUCT query
        elif result.type == "CONSTRUCT":
            triples = list(result.graph)
            print(f"Triples Returned: {len(triples)}")

            print("\nFirst 5 triples:")
            for triple in triples[:5]:
                print(triple)

        # SELECT query
        else:
            rows = list(result)

            print(f"Rows Returned: {len(rows)}")

            print("\nFirst 5 rows:")
            for row in rows[:5]:
                print(row)

    except Exception as e:
        print("ERROR:")
        print(e)

print("\nFinished running all queries.")