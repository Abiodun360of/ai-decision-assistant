def explain_result(stats_result, knowledge):
    """
    Generates a human-readable explanation
    using retrieved knowledge and data analysis results.
    """

    explanation = []

    # Explain statistical result
    if stats_result:
        explanation.append(
            f"From the data analysis, the highest number of crimes occur during the '{stats_result}' shift."
        )

    # Explain retrieved knowledge
    if knowledge:
        explanation.append(
            "Relevant background knowledge suggests the following:"
        )
        for item in knowledge:
            explanation.append(f"- {item}")

    # Add decision insight
    explanation.append(
        "This information can help decision-makers allocate resources more effectively."
    )

    return "\n".join(explanation)
