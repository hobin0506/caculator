import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout, QTextEdit

class Calculator(QMainWindow):
    """
    계산기 애플리케이션의 메인 윈도우 클래스
    """
    def __init__(self):
        """
        Calculator 윈도우 초기화
        """
        super().__init__()
        self.initUI()

    def initUI(self):
        """
        UI를 초기화하는 메서드
        """
        # 윈도우 제목 설정
        self.setWindowTitle('계산기')
        
        # 윈도우 위치와 크기 설정 (x, y, width, height)
        self.setGeometry(300, 300, 400, 500)

        # 텍스트 에디터 생성
        self.text_editor = QTextEdit()
        self.text_editor.setReadOnly(True) # 편집 불가하도록 설정

        # 메시지 버튼 생성
        message_button = QPushButton('메시지 보기', self)
        
        # 버튼 클릭 시 add_text_to_editor 메서드 연결 (시그널-슬롯)
        message_button.clicked.connect(self.add_text_to_editor)

        # QMainWindow는 레이아웃을 직접 가질 수 없으므로 중앙 위젯을 설정해야 합니다.
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.addWidget(self.text_editor) # 텍스트 에디터를 레이아웃에 추가
        layout.addWidget(message_button) # 버튼을 레이아웃에 추가
        central_widget.setLayout(layout)

    def add_text_to_editor(self):
        """
        텍스트 에디터에 "Button Clicked" 텍스트를 추가합니다.
        """
        self.text_editor.append('Button Clicked')


def main():
    """
    애플리케이션을 실행하는 메인 함수
    """
    # QApplication 인스턴스 생성
    app = QApplication(sys.argv)
    
    # Calculator 클래스의 인스턴스 생성
    calc_window = Calculator()
    
    # 윈도우를 화면에 보여줌
    calc_window.show()
    
    # 애플리케이션 이벤트 루프 시작
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
