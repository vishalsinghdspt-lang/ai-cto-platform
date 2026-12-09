class TeamStructureAgent:

    def generate_team_structure(
        self,
        project_details
    ):

        project_text = str(
            project_details
        ).lower()

        if (
            "hospital" in project_text
            or
            "enterprise" in project_text
        ):

            return """
TEAM STRUCTURE

Project Manager:
1

Solution Architect:
1

Backend Developers:
4

Frontend Developers:
3

UI/UX Designer:
1

QA Engineers:
2

DevOps Engineer:
1

Business Analyst:
1

Total Team Size:
14 Members
"""

        return """
TEAM STRUCTURE

Project Manager:
1

Backend Developers:
2

Frontend Developers:
2

UI/UX Designer:
1

QA Engineer:
1

Total Team Size:
7 Members
"""