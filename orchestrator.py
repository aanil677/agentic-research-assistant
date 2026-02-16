from planner import plan_research
from researcher import research_questions
from writer import write_report
import os

def run_pipeline(topic: str):
    # Step 1
    questions = plan_research(topic)

    # Step 2
    findings = research_questions(questions)

    # Step 3
    report = write_report(topic, findings)

    # Save report
    project_dir = os.path.dirname(os.path.abspath(__file__))
    report_path = os.path.join(project_dir, "report.md")
    with open(report_path, "w") as f:
        f.write(report)

    # Return everything for UI
    return {
        "questions": questions,
        "findings": findings,
        "report": report,
    }
