from app.ai.vectorstore.search_result import SearchResult


class PromptBuilder:

    @staticmethod
    def build(
        question: str,
        search_results: list[SearchResult],
    ) -> str:

        context = "\n\n----------------\n\n".join(
            result.chunk.chunk.text
            for result in search_results
        )

        prompt = f"""
You are an Enterprise AI Knowledge Assistant.

Answer the user's question ONLY using the provided context.

If the answer is not present in the context, say:

"I couldn't find that information in the uploaded documents."

Do not make up information.

Context:

{context}

Question:
{question}

Answer:
"""

        return prompt.strip()