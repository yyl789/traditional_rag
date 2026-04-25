import asyncio
import os
import sys

# Add project root to sys.path
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(root_dir, "code"))

from backend.model.rag_pipeline import route_stream


async def test_vanilla_pipeline():
    print("--- Testing Vanilla RAG Pipeline ---")

    test_cases = [
        ("你好", "zh-cn"),
        ("How to apply for scholarship?", "en"),
        ("CDS524的作业什么时候交？", "zh-cn"),
    ]

    bases = ["public"]

    for query, language in test_cases:
        print(f"\nQuery: {query} [{language}]")
        try:
            gen, refs = await route_stream(
                current_question=query,
                previous_questions=[],
                language=language,
                bases=bases,
            )
            print(f"Retrieved references: {len(refs)}")

            preview = ""
            async for token in gen:
                preview += token
                if len(preview) > 120:
                    break

            print(f"Answer preview: {preview[:120]}")
            print("PASS")
        except Exception as e:
            print(f"ERROR: {e}")


if __name__ == "__main__":
    asyncio.run(test_vanilla_pipeline())
