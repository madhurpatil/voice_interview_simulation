class AIInterviewer:

    def __init__(self):

        self.questions = [
            "Tell me about yourself.",
            "Explain OOP concepts.",
            "What is polymorphism?",
            "Difference between list and tuple?",
            "Why should we hire you?"
        ]

        self.index = 0

    def ask_question(self):

        if self.index < len(self.questions):
            question = self.questions[self.index]
            self.index += 1
            return question

        return None

    def evaluate_answer(self, answer):

        if len(answer.split()) > 5:
            return "Good answer."

        return "Please elaborate more."