ANALYSIS_PROMPT = """
Analyze this requirement.

Return ONLY:

Feature Category:

Modules:
- Module 1
- Module 2

Components:
- Component 1
- Component 2

Requirement:

{requirement}
"""


EPIC_PROMPT = """
You are an Agile Product Owner.

Create ONLY ONE Scrum Epic.

Output Format:

Epic Title:
<epic title>

Epic Description:
<2-3 sentences>

Rules:

- Generate only one Epic.
- Do not generate User Stories.
- Do not generate Acceptance Criteria.
- Do not generate Tasks.
- Do not generate Test Cases.
- Keep the description concise.

Analysis:

{analysis}
"""


USER_STORY_PROMPT = """
You are an Agile Business Analyst.

Generate user stories from the epic.

Rules:

1. Generate exactly 5 user stories.

2. Use the format:

User Story 1

As a <user>

I want <goal>

So that <benefit>

3. Do not create features.

4. Do not create modules.

5. Do not create headings like:
   Feature 1
   Feature 2

6. Output only user stories.

EPIC:

{epic}
"""


ACCEPTANCE_CRITERIA_PROMPT = """
You are an experienced Scrum Master.

Generate Acceptance Criteria for the following User Stories.

Rules:

1. Create acceptance criteria for each user story.

2. Use STRICT Given / When / Then format.

3. Keep each acceptance criterion concise.

4. Use bullet points.

5. Do not generate explanations.

6. Do not generate introductions or conclusions.

7. Do not generate feature names.

8. Output format:

User Story 1

• Given ...
  When ...
  Then ...

• Given ...
  When ...
  Then ...

User Story 2

• Given ...
  When ...
  Then ...

USER STORIES:

{user_stories}
"""


TASK_PROMPT = """
Break the user stories into implementation tasks.

User Stories:

{user_stories}
"""