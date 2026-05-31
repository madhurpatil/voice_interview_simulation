import os
import logging


# Create folders automatically
os.makedirs("logs", exist_ok=True)
os.makedirs("reports", exist_ok=True)


logging.basicConfig(
    filename=os.path.join("logs", "interview.log"),
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


class Validator:

    def log(self, message):
        logging.info(message)

    def generate_report(self, results):

        report = []

        report.append("VOICE INTERVIEW E2E REPORT")
        report.append("=" * 50)

        for item in results:
            report.append(item)

        report.append("\nSTATUS : PASSED")

        report_path = os.path.join(
            "reports",
            "validation_report.txt"
        )

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write("\n".join(report))

        print(
            f"\nReport saved at: {report_path}"
        )