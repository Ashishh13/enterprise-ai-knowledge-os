from app.llm.groq_client import (
    GroqLLM
)

from app.llm.prompt_builder import (
    PromptBuilder
)


class EnterpriseResponseGenerator:

    def __init__(self):

        self.llm = GroqLLM()

        self.prompt_builder = (
            PromptBuilder()
        )

    def generate(
        self,
        query,
        reranked_results
    ):

        prompt = (
            self.prompt_builder
            .build_prompt(
                query,
                reranked_results
            )
        )

        response = (
            self.llm.generate_response(
                prompt
            )
        )

        citations = []

        for idx, result in enumerate(
            reranked_results
        ):

            citations.append(
                {
                    "source": result[
                        "metadata"
                    ].get(
                        "source",
                        "Unknown"
                    ),
                    "chunk_id": result[
                        "metadata"
                    ].get(
                        "chunk_id"
                    )
                }
            )

        return {
            "answer": response,
            "citations": citations
        }