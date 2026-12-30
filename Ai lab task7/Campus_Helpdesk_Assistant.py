"""
Campus Helpdesk Assistant
Artificial Intelligence Lab - Integrated Practical

Run:
    python Campus_Helpdesk_Assistant.py

The program cleans a student's query, classifies it using keyword rules,
and uses Breadth First Search (BFS) to find a route from the Helpdesk.
"""

import re
from collections import deque

# Campus support graph: each office is a node and each connection is an edge.
SUPPORT_GRAPH = {
    "Helpdesk": ["Admission Office", "IT Office"],
    "Admission Office": ["Helpdesk", "Registration Office"],
    "IT Office": ["Helpdesk", "Finance Office"],
    "Registration Office": ["Admission Office", "Examination Office"],
    "Finance Office": ["IT Office", "Examination Office"],
    "Examination Office": ["Registration Office", "Finance Office"],
}

# Simple keyword rules for identifying the required service.
KEYWORD_RULES = {
    "Registration Office": {
        "registration", "register", "course", "enrollment", "enrolment"
    },
    "Finance Office": {
        "fee", "fees", "payment", "pay", "dues", "tuition"
    },
    "Examination Office": {
        "result", "results", "exam", "examination", "paper", "transcript"
    },
    "Admission Office": {
        "admission", "admit", "apply", "application"
    },
    "IT Office": {
        "computer", "internet", "wifi", "password", "email", "portal", "login"
    },
}


def tokenize_query(query):
    """Lowercase the query, remove punctuation, and return word tokens."""
    cleaned = re.sub(r"[^a-z\s]", " ", query.lower())
    return cleaned.split()


def classify_query(tokens):
    """Select an office by keyword rules; return None if no rule matches."""
    words = set(tokens)
    for office, keywords in KEYWORD_RULES.items():
        if words.intersection(keywords):
            return office
    return None


def breadth_first_search(graph, start, goal):
    """Return a minimum-edge route using BFS, or None if no route exists."""
    if start not in graph or goal not in graph:
        return None

    queue = deque([start])
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            route = []
            node = current
            while node is not None:
                route.append(node)
                node = parent[node]
            return list(reversed(route))

        for neighbor in graph[current]:
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)

    return None


def handle_student_query(query):
    """Process one query and display its classification and route."""
    tokens = tokenize_query(query)
    service = classify_query(tokens)

    print("\n" + "-" * 64)
    print("Student query :", query)
    print("Clean tokens  :", tokens)

    if service is None:
        print("Service       : Unknown")
        print("Assistant     : Sorry, I could not identify the service.")
        print("                Try asking about admission, registration, fees,")
        print("                examinations, or IT support.")
        return

    route = breadth_first_search(SUPPORT_GRAPH, "Helpdesk", service)
    if route is None:
        print("Assistant     : The selected office is not reachable on the map.")
        return

    print("Service       :", service)
    print("Route         :", " -> ".join(route))
    print("Connections   :", len(route) - 1)
    print("Assistant     : Please visit the", service,
          "for further assistance.")


def run_demo():
    """Run three supported examples and one unknown example for verification."""
    print("=" * 64)
    print("             CAMPUS HELPDESK ASSISTANT")
    print("             Artificial Intelligence Lab")
    print("=" * 64)

    test_queries = [
        "Where can I register for my courses?",
        "How can I pay my semester fee?",
        "Where can I check my examination result?",
        "Can you tell me the library opening hours?",
    ]

    for query in test_queries:
        handle_student_query(query)


def interactive_mode():
    """Allow a user to enter additional questions until they type exit."""
    print("\nInteractive mode. Type 'exit' to close the assistant.")
    while True:
        query = input("\nEnter your question: ").strip()
        if query.lower() == "exit":
            print("Thank you for using the Campus Helpdesk Assistant.")
            break
        if query:
            handle_student_query(query)
        else:
            print("Please enter a question.")


if __name__ == "__main__":
    run_demo()
    interactive_mode()
