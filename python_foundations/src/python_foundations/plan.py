from python_foundations.study import total_minutes


class StudyPlan:
    def __init__(self, minutes_per_session: int, session_count: int):
        self.minutes_per_session = minutes_per_session
        self.session_count = session_count

    def total_minutes(self) -> int:
        return total_minutes(self.minutes_per_session, self.session_count)
