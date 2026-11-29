from python_foundations.plan import StudyPlan


def main() -> None:
    plan = StudyPlan(25, 3)
    print(f"Study time: {plan.total_minutes()} minutes")
