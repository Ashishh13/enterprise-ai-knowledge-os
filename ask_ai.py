from app.pipelines.query_pipeline import (
    EnterpriseQueryPipeline
)

pipeline = EnterpriseQueryPipeline()

while True:

    query = input(
        "\nAsk Question (type 'exit' to quit): "
    )

    if query.lower() == "exit":

        break

    response = pipeline.ask(
        query=query
    )

    print("\nANSWER:\n")

    print(response["answer"])

    print("\nCITATIONS:\n")

    for citation in (
        response["citations"]
    ):

        print(citation)