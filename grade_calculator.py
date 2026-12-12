import csv
import os
from PyQt6.QtWidgets import QMainWindow
from gui import *


file_exist = os.path.isfile('grades.csv')

def export_file(name, attempt, scr1, scr2, scr3, scr4, final_scr) -> None:
    """
    Method for exporting scores to csv file
    :param name: Name of file
    :param attempt: Number of attempt
    :param scr1: First score
    :param scr2: Second score
    :param scr3: Third score
    :param scr4: Fourth score
    :param final_scr: Final score
    """
    with open('grades.csv', 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        header = ('Name', 'No. of Attempts', 'Score 1', 'Score 2', 'Score 3', 'Score 4', 'Final Score')
        if not file_exist:
            writer.writerow(header)
        writer.writerow([name, attempt, scr1, scr2, scr3, scr4, final_scr])

class GradeCalculator(QMainWindow, Ui_MainWindow):
    """
    Class for containing the logic for lab 2, grade calculator
    """
    def __init__(self) -> None:
        """
        Method for initialization, connections, default display and values
        """
        super().__init__()
        self.setupUi(self)
        self.default_visibility()
        self.default_scores()
        self.status_label.setText("Please Fill All Fields")
        self.attempt_edit.textChanged.connect(self.score_visibility)
        self.submit_button.clicked.connect(lambda: self.submit_button_logic())

    def default_visibility(self) -> None:
        """
        Method for setting the default visibility of the widget
        """
        self.score1_frame.setVisible(False)
        self.score2_frame.setVisible(False)
        self.score3_frame.setVisible(False)
        self.score4_frame.setVisible(False)

    def default_scores(self) -> None:
        """"
        Method for setting the default scores
        """
        self.score1_edit.setText('0')
        self.score2_edit.setText('0')
        self.score3_edit.setText('0')
        self.score4_edit.setText('0')

    def score_visibility(self) -> None:
        """
        Method for toggling the visibility of the widget by user input

        Returns: None
        """
        try:
            attempt_num = int(self.attempt_edit.text())
        except ValueError:
            return

        if attempt_num == 0:
            self.default_visibility()
            self.status_label.setText("<span style='color: red;'>Enter 1 - 4</span>")
        if attempt_num == 1:
            self.default_visibility()
            self.score1_frame.setVisible(True)
        elif attempt_num == 2:
            self.default_visibility()
            self.score1_frame.setVisible(True)
            self.score2_frame.setVisible(True)
        elif attempt_num == 3:
            self.default_visibility()
            self.score1_frame.setVisible(True)
            self.score2_frame.setVisible(True)
            self.score3_frame.setVisible(True)
        elif attempt_num == 4:
            self.score1_frame.setVisible(True)
            self.score2_frame.setVisible(True)
            self.score3_frame.setVisible(True)
            self.score4_frame.setVisible(True)
        elif attempt_num > 4:
            self.default_visibility()
            self.status_label.setText("<span style='color: red;'>Enter 1 - 4</span>")

    def submit_button_logic(self) -> None:
        """
        Method for retrieving user score input and clear screen after successful submission.
        Also calculates final score by sum of all scores with number of attempts.
        """
        try:
            student_name = self.name_edit.text().strip()
            attempt_num = int(self.attempt_edit.text())
            score1 = int(self.score1_edit.text().strip())
            score2 = int(self.score2_edit.text().strip())
            score3 = int(self.score3_edit.text().strip())
            score4 = int(self.score4_edit.text().strip())
            score_list = [score1, score2, score3, score4]

            if student_name == '':
                raise TypeError

            for char in student_name:
                if char.isdigit():
                    raise TypeError

            if self.attempt_edit.text() == '' or attempt_num < 1 or attempt_num > 4:
                raise ValueError

            for score in score_list:
                if score > 100 or score < 0:
                    raise RuntimeError

            final_score = (score1 + score2 + score3 + score4) / attempt_num
            export_file(student_name, attempt_num, score1, score2, score3, score4, final_score)
            self.status_label.setText("<span style='color: green;'>Successfully Submitted</span>")
            self.name_edit.clear()
            self.attempt_edit.clear()
            self.default_visibility()
            self.default_scores()

        except TypeError:
            self.status_label.setText("<span style='color: red;'>Enter Valid Student Name</span>")

        except ValueError:
            self.status_label.setText("<span style='color: red;'>Enter Valid Attempts 1 - 4</span>")

        except RuntimeError:
            self.status_label.setText("<span style='color: red;'>Scores Must Be 0 - 100 </span>")