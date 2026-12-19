def select_chunks(chunks, threshold):

    # Filter chunks based on the threshold
    qualified = [
        chunk for chunk in chunks
        if chunk["score"] >= threshold
    ]

    # Sort by score descending and document ID ascending
    qualified.sort(
        key=lambda chunk: (-chunk["score"], chunk["doc"])
    )

    # Return only document IDs
    return [chunk["doc"] for chunk in qualified]


def build_answer(chunks, threshold):

    # Filter chunks based on the threshold
    qualified = [
        chunk for chunk in chunks
        if chunk["score"] >= threshold
    ]

    # Abstain if no qualifying chunks are available
    if not qualified:
        return "ABSTAIN: insufficient evidence"

    # Sort by score descending and document ID ascending
    qualified.sort(
        key=lambda chunk: (-chunk["score"], chunk["doc"])
    )

    # Build answer with citation markers
    answer_parts = []

    for index, chunk in enumerate(qualified, start=1):
        answer_parts.append(
            f"{chunk['text']} [{index}]"
        )

    # Combine all answer parts
    return " ".join(answer_parts)
