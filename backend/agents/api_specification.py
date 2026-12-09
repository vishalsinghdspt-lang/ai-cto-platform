class APISpecificationAgent:

    def generate_api_specification(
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
API SPECIFICATION

AUTHENTICATION

POST /api/auth/login

POST /api/auth/register

POST /api/auth/logout

POST /api/auth/forgot-password


PATIENT MANAGEMENT

GET /api/patients

GET /api/patients/{id}

POST /api/patients

PUT /api/patients/{id}

DELETE /api/patients/{id}


DOCTOR MANAGEMENT

GET /api/doctors

POST /api/doctors

PUT /api/doctors/{id}

DELETE /api/doctors/{id}


APPOINTMENTS

GET /api/appointments

POST /api/appointments

PUT /api/appointments/{id}

DELETE /api/appointments/{id}


BILLING

GET /api/bills

POST /api/bills

PUT /api/bills/{id}

GET /api/payments
"""

        return """
API SPECIFICATION

POST /login

POST /register

GET /dashboard

GET /users

POST /users

PUT /users/{id}

DELETE /users/{id}
"""