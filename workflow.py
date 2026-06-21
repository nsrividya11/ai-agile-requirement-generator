from langgraph.graph import StateGraph
from langgraph.graph import END

from state import AgileState

import ollama

from prompts import (
    ANALYSIS_PROMPT,
    EPIC_PROMPT,
    USER_STORY_PROMPT,
    ACCEPTANCE_CRITERIA_PROMPT,
    TASK_PROMPT,
)

#LLM Function

def call_llm(prompt):
    print("\nSending prompt to Mistral...\n")

    response = ollama.chat(
        model="mistral",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nResponse received.\n")

    return response["message"]["content"]

# Node: 1 : Analysis Node

def analyze_requirement(state):
    print("Running Analysis Node")

    prompt = ANALYSIS_PROMPT.format(
        requirement=state["requirement"]
    )

    analysis = call_llm(prompt)

    state["analysis"] = analysis

    return state

# Node: 2 : Epic Generator

def generate_epic(state):
    print("Running Epic Node")

    prompt = EPIC_PROMPT.format(
        analysis=state["analysis"]
    )

    epic = call_llm(prompt)

    state["epic"] = epic

    return state

# Node: 3 : User Story Generator

def generate_user_stories(state):
    print("Running Userstories Node")

    prompt = USER_STORY_PROMPT.format(
        requirement=state["requirement"],
        epic=state["epic"]
    )

    stories = call_llm(prompt)

    state["user_stories"] = stories

    return state

# Node: 4 : Acceptance Criteria

def generate_acceptance_criteria(state):
    print("Running Acceptance criteria Node")

    prompt = ACCEPTANCE_CRITERIA_PROMPT.format(
        user_stories=state["user_stories"]
    )

    criteria = call_llm(prompt)

    state["acceptance_criteria"] = criteria

    return state

# Node: 5 : Task Breakdown

def generate_tasks(state):
    print("Running tasks Node")

    prompt = TASK_PROMPT.format(
        user_stories=state["user_stories"]
    )

    tasks = call_llm(prompt)

    state["tasks"] = tasks

    return state


def create_workflow():

    workflow = StateGraph(
        AgileState
    )

    # Creating Nodes

    workflow.add_node(
        "analysis_node",
        analyze_requirement
    )

    workflow.add_node(
        "epic_node",
        generate_epic
    )

    workflow.add_node(
        "stories_node",
        generate_user_stories
    )

    workflow.add_node(
        "criteria_node",
        generate_acceptance_criteria
    )

    workflow.add_node(
        "tasks_node",
        generate_tasks
    )

    # Defining Flow/ Edges

    workflow.set_entry_point(
        "analysis_node"
    )

    workflow.add_edge(
        "analysis_node",
        "epic_node"
    )


    workflow.add_edge(
        "epic_node",
        "stories_node"
    )

    workflow.add_edge(
        "stories_node",
        "criteria_node"
    )

    workflow.add_edge(
        "criteria_node",
        "tasks_node"
    )

    workflow.add_edge(
        "tasks_node",
        END
    )


    # Compiling the Graph

    return workflow.compile()


def run_workflow(requirement):

    graph = create_workflow()

    initial_state = {

        "requirement": requirement,

        "analysis": "",

        "epic": "",

        "user_stories": "",

        "acceptance_criteria": "",

        "tasks": ""

    }

    result = graph.invoke(
        initial_state
    )

    return result