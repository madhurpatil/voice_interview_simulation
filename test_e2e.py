from interviewer import AIInterviewer

def test_questions():

    ai = AIInterviewer()

    assert ai.ask_question() is not None