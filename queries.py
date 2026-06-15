"""Three SPARQL queries against the recipes ontology."""


def q1():
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?name
WHERE {
  ?recipe a :Recipe ;
          :name ?name .
}
"""


def q2():
    return """
PREFIX : <http://aispire.example.org/recipes/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?recipe ?name
WHERE {
  ?recipe a :Recipe ;
          :name ?name ;
          :cuisine ?cuisine .

  {
    ?cuisine skos:prefLabel "Italian" .
  }
  UNION
  {
    ?cuisine skos:altLabel "italiano" .
  }
}
"""


def q3():
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?ingredient
WHERE {
  ?recipe a :Recipe ;
          :year ?year ;
          :primaryIngredient ?ingredient .

  FILTER (?year > 2020)
}
"""