def classify_intent(query: str) -> str:
    """
    Classifies user intent based on keywords.
    This is a lightweight, local intent classifier.
    """

    query = query.lower()

    if any(word in query for word in ["crime", "robbery", "theft", "attack"]):
        return "Crime Analysis"

    if any(word in query for word in ["statistics", "trend", "increase", "decrease"]):
        return "Statistical Analysis"

    if any(word in query for word in ["map", "location", "area", "region", "gis"]):
        return "Spatial / GIS Analysis"

    if any(word in query for word in ["ai", "model", "predict", "system"]):
        return "AI Decision Support"

    return "General Inquiry"
