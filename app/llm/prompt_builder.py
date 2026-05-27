class PromptBuilder:

    def build_prompt(
        self,
        query,
        retrieved_chunks
    ):

        context = "\n\n".join([
            chunk["content"]
            for chunk in retrieved_chunks
        ])

        prompt = f"""
You are an enterprise AI assistant.

Answer ONLY from the provided context.

If the answer is not present in the context,
say:

"I could not find the answer in the provided documents."

Provide concise and accurate answers.

==================== CONTEXT ====================

{context}

==================== QUESTION ====================

{query}

==================== ANSWER ====================
"""

        return prompt