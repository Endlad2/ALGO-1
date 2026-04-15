from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QGridLayout, QGroupBox, QLabel, QPushButton, QRadioButton, QVBoxLayout, QWidget
from questions import *
from random import shuffle


app = QApplication([])


questions_s = QuestionsList()
questions_sl = questions_s.questions_sl


main_win = QWidget()
line = QVBoxLayout()
question_keys = list(questions_sl.keys())
question_index = 0
now_ans = ""
answered = ""


def show_result():
    box.hide()
    result_box.show()
    answer_button.setText("Следующий вопрос")


def show_question():
    global answered
    box.show()
    result_box.hide()
    answer_button.setText("Ответить")

    answered = ""
    for button in answers:
        button.setAutoExclusive(False)
        button.setChecked(False)
        button.setAutoExclusive(True)


def non_true():
    result_text.setText("Не правильно!")
    right_answer_text.setText(f"{now_ans}\nЭто был правильный ответ.")
    show_result()


def ans_true():
    result_text.setText("Ответ правильный!")
    right_answer_text.setText(now_ans)
    show_result()


def set_question(question_data):
    global now_ans
    
    # Отладочная информация - посмотрим структуру данных
    print("Структура вопроса:", question_data.keys())
    print("Весь вопрос:", question_data)
    
    # Получаем правильный ответ
    if "answers" in question_data and question_data["answers"]:
        now_ans = question_data["answers"][0]
    elif "correct_answer" in question_data:
        now_ans = question_data["correct_answer"]
    else:
        now_ans = "Неизвестно"
    
    # Устанавливаем текст вопроса
    if "question_t" in question_data:
        question_text.setText(question_data["question_t"])
    elif "question" in question_data:
        question_text.setText(question_data["question"])
    else:
        question_text.setText("Вопрос не найден")
    
    # Формируем список вариантов ответов
    answer_options = []
    
    # Пробуем получить варианты ответов из разных возможных ключей
    if "show_answers" in question_data:
        # Вариант 1: есть ключ 'show_answers'
        answer_options = list(question_data["show_answers"].values()) if isinstance(question_data["show_answers"], dict) else question_data["show_answers"]
    elif "answers" in question_data and len(question_data["answers"]) > 1:
        # Вариант 2: все ответы в 'answers' (первый - правильный, остальные - неправильные)
        answer_options = question_data["answers"].copy()
        shuffle(answer_options)  # Перемешиваем все ответы
    elif "options" in question_data:
        # Вариант 3: есть ключ 'options'
        answer_options = question_data["options"]
    else:
        # Если ничего не нашли, создаем тестовые варианты
        answer_options = ["Вариант 1", "Вариант 2", "Вариант 3", "Вариант 4"]
    
    # Если вариантов меньше 4, дополняем
    while len(answer_options) < 4:
        answer_options.append(f"Вариант {len(answer_options) + 1}")
    
    # Перемешиваем варианты ответов
    shuffle(answer_options)
    
    # Устанавливаем перемешанные ответы на кнопки
    for i in range(4):
        answers[i].setText(answer_options[i])
    
    show_question()


def next_question():
    global question_index

    question_index += 1
    if question_index >= len(question_keys):
        question_index = 0

    set_question(questions_sl[question_keys[question_index]])


def check_answer():
    if answer_button.text() == "Следующий вопрос":
        next_question()
        return

    if answered == now_ans:
        ans_true()
    elif answered:
        non_true()


def remember_answer():
    global answered

    button = app.sender()
    if button and button.isChecked():
        answered = button.text()


main_win.setWindowTitle("Memo Card")

question_text = QLabel("Loading...")
question_text.setAlignment(Qt.AlignCenter)

box = QGroupBox("Варианты ответов")
box_layout = QGridLayout()
q1 = QRadioButton("")
q2 = QRadioButton("")
q3 = QRadioButton("")
q4 = QRadioButton("")
answers = [q1, q2, q3, q4]

box_layout.addWidget(q1, 0, 0)
box_layout.addWidget(q2, 0, 1)
box_layout.addWidget(q3, 1, 0)
box_layout.addWidget(q4, 1, 1)
box.setLayout(box_layout)

for button in answers:
    button.toggled.connect(remember_answer)

result_box = QGroupBox("Результат")
result_layout = QVBoxLayout()
result_text = QLabel("")
result_text.setAlignment(Qt.AlignCenter)
right_answer_text = QLabel("")
right_answer_text.setAlignment(Qt.AlignCenter)
result_layout.addWidget(result_text, alignment=Qt.AlignCenter)
result_layout.addWidget(right_answer_text, alignment=Qt.AlignCenter)
result_box.setLayout(result_layout)
result_box.hide()

answer_button = QPushButton("Ответить")
answer_button.clicked.connect(check_answer)

line.addWidget(question_text, alignment=Qt.AlignCenter)
line.addWidget(box, alignment=Qt.AlignCenter)
line.addWidget(result_box, alignment=Qt.AlignCenter)
line.addWidget(answer_button, alignment=Qt.AlignCenter)

# Запускаем первый вопрос
if question_keys:
    set_question(questions_sl[question_keys[question_index]])
else:
    question_text.setText("Нет доступных вопросов")

main_win.setLayout(line)
main_win.show()
app.exec_()