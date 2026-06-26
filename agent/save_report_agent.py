import os


def save_report(symbol: str, report: str):
    """
    Save the generated report to a markdown file.
    """

    # Create filename
    filename = f"{symbol}_report.md"

    # Full path
    filepath = os.path.join(
        "results",
        filename
    )

    # Write report into file
    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as file:
        file.write(report)

    print(
        f"Report saved successfully at {filepath}"
    )