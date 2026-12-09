class CostEstimator:

    def estimate_cost(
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
Development Cost:
$80,000 - $150,000

Timeline:
8-12 Months

Team Size:
8-15 Engineers

Cloud Cost:
$500 - $2000/month

Maintenance:
$1000/month
"""

        return """
Development Cost:
$15,000 - $40,000

Timeline:
3-6 Months

Team Size:
3-5 Engineers

Cloud Cost:
$100 - $500/month

Maintenance:
$300/month
"""