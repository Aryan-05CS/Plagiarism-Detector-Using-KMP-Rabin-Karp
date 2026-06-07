def generate_report(score, matches):

    with open(
        "outputs/report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("=" * 40 + "\n")
        file.write("PLAGIARISM DETECTION REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(
            f"Similarity Score: {score:.2f}%\n\n"
        )
        if score < 30:
         risk = "LOW"
        elif score < 70:
         risk = "MEDIUM"
        else:
          risk = "HIGH"

        file.write(f"Risk Level: {risk}\n\n")

        file.write(
            f"Matched Phrases: {len(matches)}\n\n"
        )

        file.write("Detected Matches:\n")
        file.write("-" * 40 + "\n")

        for i, phrase in enumerate(matches, 1):
            file.write(f"{i}. {phrase}\n")