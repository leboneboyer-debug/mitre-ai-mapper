from mitre_ai_mapper.loader import (
    load_attack_data,
    parse_techniques
)

from mitre_ai_mapper.search import (
    get_technique,
    search_techniques,
)

from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_tfidf
)

def main():
    data = load_attack_data("data/raw/enterprise-attack-1.0.json")
    techniques = parse_techniques(data)

    query = input("Enter a technique ID or search term: ")

    if query.startswith("T"):
        result = get_technique(techniques, query)

        if result is not None:
            print(f"ID: {result.id}")
            print(f"Name: {result.name}")
            print(f"Description: {result.description}")
            print(f"URL: {result.url}")
        else:
            print("Technique not found")
    else:
        results = search_techniques(techniques, query)

        if results:
            print(f"Found {len(results)} matching techniques.")

            if len(results) > 10:
                print("Showing the first 10 results.")

            for technique in results[:10]:
                print("-" * 88)
                print(f"ID: {technique.id}")
                print(f"Name: {technique.name}")

                description = technique.description

                if len(description) > 200:
                    description = description[:200] + "..."
                
                print(f"Description: {description}")

                print(f"URL: {technique.url}")
        else:
            print("No matching techniques found.")




if __name__ == "__main__":
    corpus = corpus = [
        "That cat in the hat",
        "that hat on the mat",
        "tHat mat under the cat"
    ]
    print(
        calculate_tfidf(
            "That cat with a hat on the mat under the bat",
            calculate_inverse_document_frequency(corpus))
        )

