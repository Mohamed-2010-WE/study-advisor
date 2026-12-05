class StudyAdvisor:
    def generate_advice(self, score):
        if not self.__check_score(score):
            return
        level = self.__classify(score)
        advice = self.__select_advice(level)
        print(f"Level: {level}")
        print(f"Advice: {advice}")

    def __check_score(self, score):
        if 0 <= score <= 100:
            return True
        print("Invalid score")
        return False

    def __classify(self, score):
        if score >= 85:
            return "Excellent"
        elif score >= 70:
            return "Good"
        elif score >= 50:
            return "Practice"
        else:
            return "Support"

    def __select_advice(self, level):
        if level == "Excellent":
            return "Advanced Practice"
        elif level == "Good":
            return "Review mistakes"
        elif level == "Practice":
            return "Revise lesson"
        else:
            return "Ask for help"


advisor = StudyAdvisor()
advisor.generate_advice(90)
advisor.generate_advice(60)
advisor.generate_advice(150)