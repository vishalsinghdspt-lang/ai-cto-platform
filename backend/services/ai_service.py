from utils.file_writer import FileWriter

from agents.product_manager import ProductManagerAgent
from agents.software_architect import SoftwareArchitectAgent
from agents.database_architect import DatabaseArchitectAgent
from agents.uiux_designer import UIUXDesignerAgent
from agents.backend_engineer import BackendEngineerAgent
from agents.frontend_engineer import FrontendEngineerAgent
from utils.blueprint_generator import BlueprintGenerator
from utils.zip_generator import ZipGenerator
from agents.cto_summary import CTOSummaryAgent
from agents.roadmap_generator import RoadmapGeneratorAgent
from agents.cost_estimator import CostEstimator
from agents.team_structure import TeamStructureAgent
from agents.api_specification import APISpecificationAgent
from agents.security_review import SecurityReviewAgent
from agents.devops_strategy import DevOpsStrategyAgent
from agents.database_schema_generator import DatabaseSchemaGenerator
from agents.testing_strategy import TestingStrategyAgent
from agents.code_generator import CodeGeneratorAgent
from utils.code_writer import CodeWriter



class AIService:

    def __init__(self):

        self.product_manager = ProductManagerAgent()

        self.software_architect = (
            SoftwareArchitectAgent()
        )

        self.database_architect = (
            DatabaseArchitectAgent()
        )

        self.uiux_designer = (
            UIUXDesignerAgent()
        )

        self.backend_engineer = (
            BackendEngineerAgent()
        )

        self.frontend_engineer = (
            FrontendEngineerAgent()
        )

        self.cto_summary = CTOSummaryAgent()

        self.roadmap_agent = (
            RoadmapGeneratorAgent()
        )

        self.cost_estimator = (
            CostEstimator()
        )

        self.team_structure = (
            TeamStructureAgent()
        )

        self.api_specification = (
            APISpecificationAgent()
        )

        self.security_review = (
            SecurityReviewAgent()
        )

        self.devops_strategy = (
            DevOpsStrategyAgent()
        )

        self.testing_strategy = (
            TestingStrategyAgent()
        )

        self.database_schema_generator = (
            DatabaseSchemaGenerator()
        )

        self.code_generator = (
            CodeGeneratorAgent()
        )


    def generate_project_analysis(
        self,
        idea: str
    ):

        brd = self.product_manager.analyze_project(
            idea
        )

        architecture = (
            self.software_architect
            .generate_architecture(
                str(brd)
            )
        )

        database = (
            self.database_architect
            .generate_database_design(
                architecture
            )
        )

        database_schema = (
            self.database_schema_generator
            .generate_schema(
                str(brd)
            )
        )

        uiux = (
            self.uiux_designer
            .generate_uiux(
                str(brd)
            )
        )

        backend_design = (
            self.backend_engineer
            .generate_backend_design(
                str(brd)
            )
        )

        frontend_design = (
            self.frontend_engineer
            .generate_frontend_design(
                str(brd)
            )
        )

        roadmap = (
            self.roadmap_agent
            .generate_roadmap(
                str(brd)
            )
        )

        cost_estimation = (
            self.cost_estimator
            .estimate_cost(
                brd
            )
        )

        team_structure = (
            self.team_structure
            .generate_team_structure(
                brd
            )
        )

        api_specification = (
            self.api_specification
            .generate_api_specification(
                brd
            )
        )

        security_review = (
            self.security_review
            .generate_security_review(
                brd
            )
        )

        devops_strategy = (
            self.devops_strategy
            .generate_devops_strategy(
                brd
            )
        )

        testing_strategy = (
            self.testing_strategy
            .generate_testing_strategy(
                brd
            )
        )

        backend_code = (
            self.code_generator
            .generate_backend_code(
                str(brd)
            )
        )

        frontend_code = (
            self.code_generator
            .generate_frontend_code(
                str(brd)
            )
        )
        

        cto_summary = (
            self.cto_summary.generate_summary(
                idea
            )
        )

        blueprint = (
            BlueprintGenerator
            .generate_blueprint(
                brd,
                architecture,
                database,
                uiux,
                backend_design,
                frontend_design,
                roadmap,
                cost_estimation,
                team_structure,
                api_specification,
                security_review,
                devops_strategy,
                database_schema,
                testing_strategy,
                backend_code,
                frontend_code
            )
        )


        roadmap = (
            self.roadmap_agent
            .generate_roadmap(
                str(brd)
            )
        )

        FileWriter.save_project_documents(
            idea,
            brd,
            architecture,
            database,
            uiux,
            backend_design,
            frontend_design,
            blueprint,
            roadmap,
            cost_estimation,
            team_structure,
            api_specification,
            security_review,
            devops_strategy,
            database_schema,
            testing_strategy

        )

        zip_path = (
            ZipGenerator.create_zip(
                idea
            )
        )

        return {
            "project_name": idea,
            "cto_summary": cto_summary,
            "documents_saved": True,
            "business_analysis": brd,
            "architecture": architecture,
            "database_design": database,
            "uiux_design": uiux,
            "backend_design": backend_design,
            "frontend_design": frontend_design,
            "blueprint_generated": True,
            "zip_file": zip_path,
            "roadmap": roadmap,
            "cost_estimation": cost_estimation,
            "team_structure": team_structure,
            "api_specification": api_specification,
            "security_review": security_review,
            "devops_strategy": devops_strategy,
            "database_schema": database_schema,
            "testing_strategy": testing_strategy,
            "backend_code": backend_code,
            "frontend_code": frontend_code,
            "backend_code": backend_code,
            "frontend_code": frontend_code,
        }