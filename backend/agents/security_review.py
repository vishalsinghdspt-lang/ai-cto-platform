class SecurityReviewAgent:

    def generate_security_review(
        self,
        project_details
    ):

        return """
SECURITY REVIEW

Authentication:
JWT Authentication

Authorization:
Role Based Access Control

Password Security:
BCrypt Password Hashing

Data Security:
HTTPS Everywhere

Database Security:
Parameterized Queries

API Security:
Rate Limiting

Compliance:
GDPR
HIPAA
OWASP Top 10

Monitoring:
Audit Logs
Activity Tracking
"""