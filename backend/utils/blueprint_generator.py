class BlueprintGenerator:

    @staticmethod
    def generate_blueprint(
        brd,
        architecture,
        database,
        uiux,
        backend_design,
        frontend_design,
        Roadmap,
        cost_estimation,
        team_structure,
        api_specification,
        security_review,
        devops_strategy,
        database_schema,
        testing_strategy,
        backend_code,
        frontend_code

    ):

        return f"""
# COMPLETE PROJECT BLUEPRINT

## Business Requirements

{brd}

---

## Architecture

{architecture}

---

## Database Design

{database}

---

## UI/UX Design

{uiux}

---

## Backend Design

{backend_design}

---

## Frontend Design

{frontend_design}

## Database Schema

{database_schema}

---

## Testing Strategy

{testing_strategy}


## Backend Code

{backend_code}

---

## Frontend Code

{frontend_code}

"""