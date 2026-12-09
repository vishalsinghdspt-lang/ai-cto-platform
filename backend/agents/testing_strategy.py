class TestingStrategyAgent:

    def generate_testing_strategy(
        self,
        project_details
    ):

        return """
TESTING STRATEGY

Unit Testing
- Service Layer Tests
- Repository Tests
- Utility Tests

Integration Testing
- API Integration Tests
- Database Integration Tests

API Testing
- Postman Collection
- Swagger Validation

Performance Testing
- Load Testing
- Stress Testing

Security Testing
- Authentication Testing
- Authorization Testing
- OWASP Testing

User Acceptance Testing
- End User Validation
- Business Workflow Validation
"""