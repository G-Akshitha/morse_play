import os
from datetime import datetime
from user_manager import get_reports_folder

def generate_report(profile_name, session_logs, score):
    """
    Generates a text report of the game session.
    Parameters:
        profile_name (str): Name of the current player.
        session_logs (list): List of dictionaries containing letter, speed, detected, correct, timestamp.
        score (int): Final score.
    Returns:
        str: Path of the generated report.
    """

    reports_folder = get_reports_folder(profile_name)

    # Create the folder if it doesn't exist
    os.makedirs(reports_folder, exist_ok=True)
    filename = os.path.join(reports_folder,datetime.now().strftime("Session_Report_%Y%m%d_%H%M%S.txt"))

    with open(filename, "w", encoding="utf-8") as report:
        report.write("=" * 70 + "\n")
        report.write("        MORSEPLAY SESSION PERFORMANCE REPORT\n")
        report.write("=" * 70 + "\n\n")

        report.write(f"Player       : {profile_name}\n")
        report.write(f"Session Date : {datetime.now().strftime('%d-%m-%Y')}\n")
        report.write(f"Session Time : {datetime.now().strftime('%I:%M:%S %p')}\n\n")

        if not session_logs:
            report.write("No session data available.\n")
            return filename

        # Calculating Metrics
        total_symbols = len(session_logs)
        total_speed = sum(item["speed"] for item in session_logs)
        average_speed = total_speed / total_symbols
        fastest = min(session_logs, key=lambda x: x["speed"])
        slowest = max(session_logs, key=lambda x: x["speed"])

        # Summary
        report.write("SESSION SUMMARY\n")
        report.write("-" * 70 + "\n")

        report.write(f"Final Score          : {score}\n")
        report.write(f"Symbols Completed    : {total_symbols}\n")
        report.write(f"Average Speed        : {average_speed:.2f} ms\n")
        report.write(f"Fastest Response     : {fastest['letter']} ({fastest['speed']} ms)\n")
        report.write(f"Slowest Response     : {slowest['letter']} ({slowest['speed']} ms)\n")

        report.write("\n")

        # Detailed Table
        report.write("=" * 90 + "\n")
        report.write(
            f"{'Letter':<10}"
            f"{'Detected':<12}"
            f"{'Correct':<10}"
            f"{'Speed(ms)':<12}"
            f"{'Score':<10}"
            f"{'Timestamp':<25}\n"
        )
        report.write("=" * 90 + "\n")

        for item in session_logs:
            report.write(
                f"{item['letter']:<10}"
                f"{item['detected']:<12}"
                f"{str(item['correct']):<10}"
                f"{item['speed']:<12}"
                f"{item['score']:<10}"
                f"{datetime.fromtimestamp(item['timestamp']).strftime('%H:%M:%S'):<25}\n"
            )

        report.write("=" * 90 + "\n")
        report.write("End of Report\n")

    return filename