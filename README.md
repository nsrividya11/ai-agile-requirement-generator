# 🚀 AI Agile Requirement Generator

## Overview

AI Agile Requirement Generator is a LangGraph-powered application that automatically converts software requirements into Agile artifacts.

The application takes a business or software requirement as input and generates:

* Requirement Analysis
* Scrum Epic
* User Stories
* Acceptance Criteria
* Task Breakdown

The workflow is powered by LangGraph and a locally hosted Mistral LLM through Ollama.

---

## Features

✅ Requirement Analysis

✅ Epic Generation

✅ User Story Generation

✅ Acceptance Criteria Generation

✅ Task Breakdown Generation

✅ LangGraph Stateful Workflow

✅ Local LLM using Ollama + Mistral

✅ PDF Export

✅ Streamlit UI

---

## Architecture

```text
Requirement
      ↓
Requirement Analysis
      ↓
Epic Generation
      ↓
User Story Generation
      ↓
Acceptance Criteria Generation
      ↓
Task Breakdown
```

The output from each stage is stored in a shared LangGraph state object and passed to the next node in the workflow.

---

## Tech Stack

### AI & Workflow

* LangGraph
* LangChain
* Ollama
* Mistral

### Frontend

* Streamlit

### PDF Generation

* ReportLab

### Programming Language

* Python

---

## Project Structure

```text
agile-requirement-generator/

│
├── app.py
├── workflow.py
├── state.py
├── prompts.py
├── pdf_utils.py
├── requirements.txt
├── README.md
└── screenshots/
```

---

## Workflow Explanation

### 1. Requirement Analysis Node

Analyzes the requirement and extracts:

* Feature Category
* Modules
* Components

---

### 2. Epic Generation Node

Creates a Scrum Epic based on the analyzed requirement.

---

### 3. User Story Generation Node

Generates user stories using Agile format:

```text
As a user

I want ...

So that ...
```

---

### 4. Acceptance Criteria Node

Generates acceptance criteria using:

```text
Given

When

Then
```

format.

---

### 5. Task Generation Node

Creates implementation tasks for developers.

---

## Example Input

```text
Build a Login System with Google Authentication.

Users should be able to:

- Login using email/password
- Login using Google
- Logout securely
- Reset password
```

---

## Example Output

### Epic

```text
Epic Title:
Implement Authentication System

Epic Description:
Provide secure authentication using
email/password and Google login.
```

### User Story

```text
As a user

I want to login using Google

So that I can access the application quickly.
```

### Acceptance Criteria

```text
Given a registered user

When valid credentials are entered

Then access should be granted.
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/nsrividya11/agile-requirement-generator.git
```

Move into the project directory:

```bash
cd agile-requirement-generator
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download Ollama from:

https://ollama.com

Pull Mistral:

```bash
ollama pull mistral
```

Verify:

```bash
ollama list
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Screenshots

### Home Page

![(Add Screenshot Here)](<Screenshots/HomePage.png>)

### Generating Agile Artifacts

![(Add Screenshot Here)](<Screenshots/GeneratingAgileArtifacts.png>)

### Requirement Analysis

![(Add Screenshot Here)](<Screenshots/RequirementAnalysis.png>)

### User Stories

![(Add Screenshot Here)](Screenshots/UserStories.png)

### Acceptance Criteria

![(Add Screenshot Here)](Screenshots/AcceptanceCriteria.png)

### PDF Export

![(Add Screenshot Here)](Screenshots/DownlodablePDF.png)

---

## Key Concepts Demonstrated

* LangGraph State Management
* Multi-Step AI Workflows
* Prompt Chaining
* Local LLM Integration
* Agile Artifact Generation
* Streamlit Application Development
* PDF Report Generation

---

## Future Enhancements

* Jira Integration
* Azure DevOps Integration
* Story Point Estimation
* Sprint Planning Recommendations
* Multi-Agent Review Workflow
* Export to Excel and Word
