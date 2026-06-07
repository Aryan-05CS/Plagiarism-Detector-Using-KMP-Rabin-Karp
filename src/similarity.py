def calculate_similarity(phrases1, phrases2):

    set1 = set(phrases1)
    set2 = set(phrases2)

    if not set1 or not set2:
        return 0.0

    common = set1.intersection(set2)

    similarity = (len(common) / max(len(set1), len(set2))) * 100

    return similarity