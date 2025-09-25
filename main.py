import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QMessageBox, QWidget, QVBoxLayout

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

        # 메시지 버튼 생성
        message_button = QPushButton('메시지 보기', self)
        
        # 버튼 클릭 시 showMessageBox 메서드 연결 (시그널-슬롯)
        message_button.clicked.connect(self.showMessageBox)

        # QMainWindow는 레이아웃을 직접 가질 수 없으므로 중앙 위젯을 설정해야 합니다.
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.addWidget(message_button)
        central_widget.setLayout(layout)

    def showMessageBox(self):
        """
        "Button Clicked" 메시지를 보여주는 메시지 박스를 생성합니다.
        """
        QMessageBox.information(self, '알림', 'Button Clicked')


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
