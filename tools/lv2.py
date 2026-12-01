"""Shared helpers for the Level 2 authoring files (Modules 6–10)."""
from lessons_1_2 import P

def PR(topic, explain, drill, bug, practice, review):
    """The five AI learning prompts every lesson carries, specialised to the lesson's topic."""
    return [
        P("Concept explanation", topic, "I am learning " + topic + " in JavaScript.", explain, "Beginner-friendly language, short runnable examples, no libraries.", "I can explain the idea in my own words and predict small programs.", "Finish with three quick questions for me to answer."),
        P("Code prediction", topic + " drill", "I have practised " + topic + ".", drill, "Wait for my answer before revealing each result.", "Each question has exactly one correct output.", "Explain any I miss with a step-by-step trace."),
        P("Debugging", topic + " bug", bug, "Help me find the cause with questions instead of giving me the fix.", "Do not rewrite my program.", "I locate and fix the bug myself.", "Suggest the console.log lines that would reveal the problem."),
        P("Exercise generation", topic + " practice", "I finished the " + topic + " exercises.", practice, "Fictional data and exact expected output.", "Each exercise has tests I can run.", "Put the solutions in a separate hidden section."),
        P("Code review", topic + " review", "Here is my code that uses " + topic + ".", review, "Explain each suggestion briefly and keep behaviour identical.", "The code is clearer and has no hidden mutation or edge-case bug.", "List the changes in order of importance."),
    ]
