from app.pipelines.ingestion_pipeline import (
    EnterpriseIngestionPipeline
)

pipeline = EnterpriseIngestionPipeline()

result = pipeline.ingest_pdf(
    "data/raw/Rise_Policy_Wordings.pdf"
)

pipeline.ingest_pdf(
    "data/raw/insurance_policy.pdf"
)

pipeline.ingest_pdf(
    "data/raw/research_rag_paper.pdf"
)

pipeline.ingest_docx(
    "data/raw/employee_handbook.docx"
)

print(result)