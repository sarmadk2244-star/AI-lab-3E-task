"""
CAMPUS SERVICE GUIDE
Artificial Intelligence Lab - Practical 07

A rule-based student assistant that:
1. cleans and tokenizes a student's query,
2. recognizes a campus service using keyword rules,
3. finds a minimum-edge route with Breadth-First Search (BFS),
4. prints the route and a short helpful response.

Python 3.8+ | No external packages required
"""

import re
from collections import deque

# ------------------------------------------------------------
# 1. CAMPUS GRAPH
# Each office is a node. Each direct corridor is an edge.
# The graph is undirected and unweighted.
# ------------------------------------------------------------
CAMPUS_GRAPH = {
    "Helpdesk": ["Admission Office", "IT Office"],
    "Admission Office": ["Helpdesk", "Registration Office"],
    "IT Office": ["Helpdesk", "Finance Office"],
    "Registration Office": ["Admission Office", "Examination Office"],
    "Finance Office": ["IT Office", "Examination Office"],
    "Examination Office": ["Registration Office", "Finance Office"],
}

# ------------------------------------------------------------
# 2. KEYWORD RULES
# ------------------------------------------------------------
SERVICE_RULES = {
    "Registration Office": {
        "keywords": {"registration", "register", "course", "courses",
                     "enrollment", "enrolment", "semester"},
        "response": "Please visit the Registration Office for course registration and enrollment help."
    },
    "Finance Office": {
        "keywords": {"fee", "fees", "payment", "pay", "dues", " challan",
                     "tuition", "voucher"},
        "response": "Please visit the Finance Office for fee, payment, or dues assistance."
    },
    "Examination Office": {
        "keywords": {"result", "results", "exam", "examination", "paper",
                     "transcript", "marks", "date sheet"},
        "response": "Please visit the Examination Office for examination, result, or transcript assistance."
    },
    "Admission Office": {
        "keywords": {"admission", "admit", "apply", "application", "eligibility"},
        "response": "Please visit the Admission Office for admission and application guidance."
    },
    "IT Office": {
        "keywords": {"computer", "internet", "wifi", "password", "portal",
                     "login", "email", "network"},
        "response": "Please visit the IT Office for computer, internet, Wi-Fi, or portal support."
    },
}

UNKNOWN_RESPONSE = (
    "Sorry, I could not identify that service. Please try keywords such as "
    "admission, registration, fee, examination, or internet."
)


def tokenize_query(query):
    """Lowercase, remove punctuation, and split the query into word tokens."""
    cleaned_text = query.lower()
    cleaned_text = re.sub(r"[^a-z\s]", " ", cleaned_text)
    return cleaned_text.split()


def classify_query(tokens):
    """
    Apply keyword rules and return the best matching service.
    The service with the greatest number of matched keywords is selected.
    If scores tie, the order in SERVICE_RULES is used.
    """
    token_set = set(tokens)
    best_service = None
    best_score = 0

    for service, details in SERVICE_RULES.items():
        score = len(token_set.intersection(details["keywords"]))
        if score > best_score:
            best_score = score
            best_service = service

    return best_service


def breadth_first_search(graph, start, goal):
    """
    Return the shortest route (fewest edges) using BFS.
    A FIFO queue stores paths. A visited set prevents repeated exploration.
    Return None if the goal cannot be reached.
    """
    if start not in graph or goal not in graph:
        return None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current_node = path[-1]

        if current_node == goal:
            return path

        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def handle_student_query(query, show_tokens=True):
    """Process one student query and return a result dictionary."""
    tokens = tokenize_query(query)
    service = classify_query(tokens)

    if show_tokens:
        print("Student query :", query)
        print("Clean tokens  :", tokens)

    if service is None:
        print("Service       : Not recognized")
        print("Route         : Not available")
        print("Assistant     :", UNKNOWN_RESPONSE)
        return {
            "query": query,
            "tokens": tokens,
            "service": None,
            "route": None,
            "response": UNKNOWN_RESPONSE,
        }

    route = breadth_first_search(CAMPUS_GRAPH, "Helpdesk", service)

    if route is None:
        response = "The service was identified, but no route is available in the campus graph."
        print("Service       :", service)
        print("Route         : Not available")
        print("Assistant     :", response)
    else:
        response = SERVICE_RULES[service]["response"]
        print("Service       :", service)
        print("Route         :", " -> ".join(route))
        print("Connections   :", len(route) - 1)
        print("Assistant     :", response)

    return {
        "query": query,
        "tokens": tokens,
        "service": service,
        "route": route,
        "response": response,
    }


def run_verification_tests():
    """Run the three recognized examples and one unknown example."""
    test_queries = [
        "Where can I register for my courses?",
        "How can I pay my semester fee?",
        "Where can I check my examination result?",
        "Can you tell me the library opening hours?",
    ]

    print("\n" + "=" * 68)
    print("              REQUIRED VERIFICATION TESTS")
    print("=" * 68)
    for number, query in enumerate(test_queries, start=1):
        print("\n" + "-" * 68)
        print("TEST", number)
        handle_student_query(query)


def main():
    print("=" * 68)
    print("                    CAMPUS SERVICE GUIDE")
    print("                  Artificial Intelligence Lab")
    print("=" * 68)

    run_verification_tests()

    print("\n" + "=" * 68)
    print("You can now ask your own campus question.")
    print("Type 'exit' to close the program.")
    print("=" * 68)

    while True:
        try:
            query = input("\nEnter your question: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram closed. Thank you!")
            break

        if query.lower() in {"exit", "quit"}:
            print("Thank you for using Campus Service Guide!")
            break

        if not query:
            print("Please enter a question. Empty input cannot be processed.")
            continue

        print()
        handle_student_query(query)


if __name__ == "__main__":
    main()
