#主页面
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QPushButton, QLabel, QLineEdit, QFrame, QMessageBox, QComboBox, QVBoxLayout, QScrollArea,QPlainTextEdit
from PyQt5.QtGui import QIcon, QFont, QColor, QPixmap
from PyQt5.QtCore import Qt, QSize
from Database import Database
from kyber import Kyber512, Kyber768, Kyber1024
import sys
import AES_CBC
import gen_shares
import ast
from stickers import *
import client
import multiply

class Main(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.set_ui(username)
        self.username = username
        self.database = Database('./data.db')

    def set_ui(self,username):
        self.setWindowTitle('基于Kyber算法的安全多方计算系统')
        self.setWindowIcon(QIcon("./IMG/window_image.png"))
        self.setStyleSheet("QMainWindow { background-color: #F5FFFF; }")
        self.setFixedSize(1200, 900)
        self.setFont(QFont('Consolas'))
        self.add_button()
        self.add_image_button()
        self.add_label1()
        self.add_label2()
        self.add_label3(username)
        self.add_picture()
        self.add_line()
        self.add_combobox()
        self.add_picture_label()

    def add_button(self):
        self.introduction_pushbutton = QPushButton("项目介绍",self)
        self.key_gen_pushbutton = QPushButton("密钥生成",self)
        self.c_enc_gen_pushbutton = QPushButton("生成共享密钥和挑战",self)
        self.shared_key_pushbutton = QPushButton("计算共享密钥",self)
        self.aes_button = QPushButton("AES加解密",self)
        self.shares_button = QPushButton("分发秘密",self)
        self.reconstruct_button = QPushButton("重构秘密", self)
        self.verify_button = QPushButton("验证秘密", self)
        self.communicate_button = QPushButton("进行会话", self)
        self.gen_button1 = QPushButton("生成",self)
        self.gen_button2 = QPushButton("生成",self)
        self.gen_button3 = QPushButton("生成", self)
        self.gen_button4 = QPushButton("生成",self)
        self.gen_button5 = QPushButton("生成", self)
        self.gen_button6 = QPushButton("生成", self)
        self.gen_button7 = QPushButton("验证", self)

        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                             "border: none;"  # 移除边框
                             "text-align:left;"
                             "background-color: white;"  # 设置背景色，可选
                             "}"
                             )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                             "border: none;"  # 移除边框
                             "text-align:left;"
                             "background-color: #F5FFFF;"  # 设置背景色，可选
                             "}"
                             )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "text-align:left;"
                                              "border: none;"  # 移除边框
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                              "text-align:left;"
                                              "border: none;"  # 移除边框
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.aes_button.setStyleSheet("QPushButton {"
                                              "text-align:left;"
                                              "border: none;"  # 移除边框
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.shares_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.verify_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.communicate_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.gen_button1.setStyleSheet("QPushButton {"
                                              "background-color: #66ccff;"  # 设置背景色，可选
                                              "}"
                                              )
        self.gen_button2.setStyleSheet("QPushButton {"
                                       "background-color: #66ccff;"  # 设置背景色，可选
                                       "}"
                                       )
        self.gen_button3.setStyleSheet("QPushButton {"
                                       "background-color: #66ccff;"  # 设置背景色，可选
                                       "}"
                                       )
        self.gen_button4.setStyleSheet("QPushButton {"
                                       "background-color: #66ccff;"  # 设置背景色，可选
                                       "}"
                                       )
        self.gen_button5.setStyleSheet("QPushButton {"
                                       "background-color: #66ccff;"  # 设置背景色，可选
                                       "}"
                                       )


        self.introduction_pushbutton.setFixedSize(300, 40)
        self.key_gen_pushbutton.setFixedSize(300, 40)
        self.c_enc_gen_pushbutton.setFixedSize(300, 40)
        self.shared_key_pushbutton.setFixedSize(300, 40)
        self.aes_button.setFixedSize(300,40)
        self.shares_button.setFixedSize(300,40)
        self.reconstruct_button.setFixedSize(300,40)
        self.verify_button.setFixedSize(300,40)
        self.communicate_button.setFixedSize(300,40)

        self.introduction_pushbutton.move(0, 60)
        self.key_gen_pushbutton.move(0, 100)
        self.c_enc_gen_pushbutton.move(0, 140)
        self.shared_key_pushbutton.move(0, 180)
        self.aes_button.move(0, 220)
        self.shares_button.move(0, 260)
        self.reconstruct_button.move(0,300)
        self.verify_button.move(0,340)
        self.communicate_button.move(0,380)
        self.gen_button1.move(1100,800)
        self.gen_button2.move(1100, 800)
        self.gen_button3.move(1100, 800)
        self.gen_button4.move(1100, 800)
        self.gen_button5.move(1100, 800)
        self.gen_button6.move(1100, 800)
        self.gen_button7.move(1100, 800)

        self.introduction_pushbutton.setIcon(QIcon('./IMG/home.png'))
        self.key_gen_pushbutton.setIcon(QIcon('./IMG/key.png'))
        self.c_enc_gen_pushbutton.setIcon(QIcon('./IMG/enc.png'))
        self.shared_key_pushbutton.setIcon(QIcon('./IMG/shared.png'))
        self.aes_button.setIcon(QIcon('./IMG/aes.png'))
        self.shares_button.setIcon(QIcon('./IMG/shares.png'))
        self.reconstruct_button.setIcon(QIcon('./IMG/construct.png'))
        self.communicate_button.setIcon(QIcon('./IMG/bubble.png'))
        self.verify_button.setIcon(QIcon('./IMG/verify.png'))

        self.introduction_pushbutton.clicked.connect(self.to_introduction)
        self.key_gen_pushbutton.clicked.connect(self.key_gen)
        self.c_enc_gen_pushbutton.clicked.connect(self.c_gen)
        self.shared_key_pushbutton.clicked.connect(self.shared_key_gen)
        self.aes_button.clicked.connect(self.aes_enc_dec)
        self.shares_button.clicked.connect(self.generate_shares)
        self.reconstruct_button.clicked.connect(self.construct_secret)
        self.communicate_button.clicked.connect(self.begin_communicate)
        self.verify_button.clicked.connect(self.verify)
        self.gen_button1.clicked.connect(self.gen1)
        self.gen_button2.clicked.connect(self.gen2)
        self.gen_button3.clicked.connect(self.gen3)
        self.gen_button4.clicked.connect(self.gen4)
        self.gen_button5.clicked.connect(self.gen5)
        self.gen_button6.clicked.connect(self.gen6)
        self.gen_button7.clicked.connect(self.gen7)

        self.gen_button1.setEnabled(False)
        self.gen_button2.setEnabled(False)
        self.gen_button3.setEnabled(False)
        self.gen_button4.setEnabled(False)
        self.gen_button5.setEnabled(False)
        self.gen_button7.setEnabled(False)

        self.gen_button1.hide()
        self.gen_button2.hide()
        self.gen_button3.hide()
        self.gen_button4.hide()
        self.gen_button5.hide()
        self.gen_button6.hide()
        self.gen_button7.hide()

    def add_label1(self):
        self.introduction_title = QLabel("基于Kyber的安全多方计算系统",self)
        self.pk_text_label = QLabel("<h1>公钥</h1>", self)
        self.sk_text_label = QLabel("<h1>私钥</h1>", self)
        self.c_label = QLabel("<h1>生成挑战</h1>", self)
        self.k_label = QLabel("<h1>生成共享密钥</h1>", self)
        self.input_pk_label = QLabel("<h1>输入目标公钥</h1>", self)

        self.public_key_label = QLabel(self)
        self.secret_key_label = QLabel(self)
        self.challenge_label = QLabel(self)
        self.key_label = QLabel(self)

        self.public_key_label.setWordWrap(True)
        self.secret_key_label.setWordWrap(True)
        self.challenge_label.setWordWrap(True)
        self.key_label.setWordWrap(True)

        self.introduction_title.setFont(QFont("Roman times",20,QFont.Bold))
        self.public_key_label.setStyleSheet("QLabel {"
                            "  border: 2px solid black;"
                            "  padding: 10px white;"
                            "  background-color:white;"
                            "}")
        self.secret_key_label.setStyleSheet("QLabel {"
                                            "  border: 2px solid black;"
                                            "  padding: 10px white;"
                                            "  background-color:white;"
                                            "}")
        self.challenge_label.setStyleSheet("QLabel {"
                                            "  border: 2px solid black;"
                                            "  padding: 10px white;"
                                            "  background-color:white;"
                                            "}")
        self.key_label.setStyleSheet("QLabel {"
                                            "  border: 2px solid black;"
                                            "  padding: 10px white;"
                                            "  background-color:white;"
                                            "}")

        self.public_key_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.secret_key_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.challenge_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.key_label.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.pk_scroll_area = QScrollArea(self)
        self.pk_scroll_area.setWidget(self.public_key_label)
        self.pk_scroll_area.setWidgetResizable(True)  # 使 QScrollArea 根据 QLabel 的大小调整
        self.sk_scroll_area = QScrollArea(self)
        self.sk_scroll_area.setWidget(self.secret_key_label)
        self.sk_scroll_area.setWidgetResizable(True)
        self.challenge_area = QScrollArea(self)
        self.challenge_area.setWidget(self.challenge_label)
        self.challenge_area.setWidgetResizable(True)
        self.key_area = QScrollArea(self)
        self.key_area.setWidget(self.key_label)
        self.key_area.setWidgetResizable(True)

        # 设置布局
        self.introduction_title.setFixedSize(600, 40)
        self.pk_scroll_area.setFixedSize(700, 300)
        self.sk_scroll_area.setFixedSize(700, 300)
        self.challenge_area.setFixedSize(700, 200)
        self.key_area.setFixedSize(700, 200)
        self.c_label.setFixedSize(250, 50)
        self.k_label.setFixedSize(250, 50)
        self.input_pk_label.setFixedSize(250,50)

        self.introduction_title.move(730,70)
        self.pk_text_label.move(300, 20)
        self.pk_scroll_area.move(300, 100)
        self.sk_text_label.move(300, 420)
        self.sk_scroll_area.move(300, 500)
        self.c_label.move(300, 20)
        self.challenge_area.move(300, 100)
        self.k_label.move(300,350)
        self.key_area.move(300,420)
        self.input_pk_label.move(300, 650)

        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.c_label.hide()
        self.challenge_area.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.input_pk_label.hide()

    def add_label2(self):
        self.input_sk_label = QLabel("<h1>输入私钥</h1>", self)
        self.input_c_label = QLabel("<h1>输入挑战</h1>", self)
        self.input_label = QLabel("<h1>需要加密或解密的消息</h1>", self)
        self.input_key_label = QLabel("<h1>输入密钥</h1>", self)
        self.calculate_key_label = QLabel("<h1>计算共享密钥</h1>", self)
        self.result_label = QLabel("<h1>结果</h1>", self)
        self.num_label = QLabel("<h1>输入分片数量:<h1>", self)
        self.threshold_label = QLabel("<h1>输入门限值:<h1>",self)
        self.secret_label = QLabel("<h1>输入秘密:<h1>",self)
        self.p_label = QLabel("<h1>输入素数:<h1>", self)
        self.g_label = QLabel("<h1>输入公共g:<h1>", self)
        self.input_secret_label = QLabel("<h1>输入验证秘密:<h1>", self)
        self.guarantee_label = QLabel("<h1>输入承诺:<h1>", self)
        self.g_label2 = QLabel("<h1>输入公共g:<h1>", self)

        self.shared_key_label = QLabel(self)
        self.output_label = QLabel(self)

        self.shared_key_label.setWordWrap(True)
        self.output_label.setWordWrap(True)

        self.shared_key_label.setStyleSheet("QLabel {"
                                     "  border: 2px solid black;"
                                     "  padding: 10px white;"
                                     "  background-color:white;"
                                     "}")
        self.output_label.setStyleSheet("QLabel {"
                                     "  border: 2px solid black;"
                                     "  padding: 10px white;"
                                     "  background-color:white;"
                                     "}")

        self.shared_key_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.output_label.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.shared_key_area = QScrollArea(self)
        self.shared_key_area.setWidget(self.shared_key_label)
        self.shared_key_area.setWidgetResizable(True)
        self.output_area = QScrollArea(self)
        self.output_area.setWidget(self.output_label)
        self.output_area.setWidgetResizable(True)

        self.input_sk_label.setFixedSize(250, 50)
        self.input_c_label.setFixedSize(250, 50)
        self.input_label.setFixedSize(400, 50)
        self.input_key_label.setFixedSize(250, 50)
        self.calculate_key_label.setFixedSize(250, 50)
        self.result_label.setFixedSize(250, 50)
        self.num_label.setFixedSize(240, 40)
        self.threshold_label.setFixedSize(240, 40)
        self.secret_label.setFixedSize(240, 40)
        self.p_label.setFixedSize(240, 40)
        self.g_label.setFixedSize(240, 40)
        self.input_secret_label.setFixedSize(240, 40)
        self.guarantee_label.setFixedSize(240, 40)
        self.g_label2.setFixedSize(240, 40)
        self.shared_key_area.setFixedSize(700, 200)
        self.output_area.setFixedSize(700, 200)

        self.input_sk_label.move(300, 350)
        self.input_c_label.move(300, 650)
        self.input_label.move(300, 350)
        self.input_key_label.move(300, 650)
        self.calculate_key_label.move(300, 20)
        self.result_label.move(300, 20)
        self.num_label.move(300, 500)
        self.threshold_label.move(300, 600)
        self.secret_label.move(300, 700)
        self.p_label.move(300, 800)
        self.g_label.move(300, 400)
        self.input_secret_label.move(300, 600)
        self.guarantee_label.move(300, 700)
        self.g_label2.move(300, 500)
        self.shared_key_area.move(300,80)
        self.output_area.move(300,80)

        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.calculate_key_label.hide()
        self.shared_key_area.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.result_label.hide()
        self.output_area.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.secret_label.hide()
        self.p_label.hide()
        self.g_label.hide()
        self.input_secret_label.hide()
        self.guarantee_label.hide()
        self.g_label2.hide()

    def add_label3(self,username):
        self.result2_label = QLabel("<h1>结果</h1>", self)
        self.username_label = QLabel(self)
        self.username_label.setText(username)
        self.function_label = QLabel("功能列表",self)

        self.output2_label = QLabel(self)
        self.output3_label = QLabel(self)

        self.output2_label.setWordWrap(True)
        self.output3_label.setWordWrap(True)

        self.output2_label.setStyleSheet("QLabel {"
                                        "  border: 2px solid black;"
                                        "  padding: 10px white;"
                                        "  background-color:white;"
                                        "}")
        self.output3_label.setStyleSheet("QLabel {"
                                         "  border: 2px solid black;"
                                         "  padding: 10px white;"
                                         "  background-color:white;"
                                         "}")

        self.output2_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.output3_label.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.output2_area = QScrollArea(self)
        self.output2_area.setWidget(self.output2_label)
        self.output2_area.setWidgetResizable(True)
        self.output3_area = QScrollArea(self)
        self.output3_area.setWidget(self.output3_label)
        self.output3_area.setWidgetResizable(True)

        self.username_label.setFont(QFont("Roman times",15,QFont.Bold))
        self.function_label.setFont(QFont("Roman times",20,QFont.Bold))

        self.result2_label.setFixedSize(250, 60)
        self.output2_area.setFixedSize(700, 200)
        self.output3_area.setFixedSize(700, 200)
        self.username_label.setFixedSize(200,50)
        self.function_label.setFixedSize(150,40)

        self.result2_label.move(300, 20)
        self.output2_area.move(300,80)
        self.output3_area.move(300, 80)
        self.username_label.move(70,0)
        self.function_label.move(300,480)

        self.result2_label.hide()
        self.output2_area.hide()
        self.output3_area.hide()

    def add_picture(self):
        self.frame = QFrame(self)  # 这里采用 QFrame, 如果直接对self进行背景设置，似乎没有那么简单容易控制
        self.frame.resize(900, 472)
        self.frame.move(300, 0)
        self.frame.setStyleSheet(
            'background-image: url("./IMG/background.png"); background-repeat: no-repeat; text-align:center;')
        self.frame.lower()

    def add_image_button(self):
        self.image1_button = QPushButton("软件说明\n点击阅读软件详细介绍\n——基于kyber算法的安全多方计算系统", self)
        self.image1_button.setStyleSheet("text-align:center;")

        # setting geometry of button
        self.image1_button.setGeometry(900, 200, 300, 100)

        # adding action to a button

        # setting icon to the button
        self.image1_button.setIcon(QIcon('./IMG/image1.png'))

        self.image3_button = QPushButton(self)
        self.image3_button.setStyleSheet(
                                        "text-align:left;"
                                              )
        self.image3_button.setText("AES加解密\n基于分组密码AES加解密消息")
        #self.image2_button.setFont(QFont("Roman times", 10))
        self.image3_button.setGeometry(610, 530, 270, 100)
        self.image3_button.setIcon(QIcon('./IMG/image.png'))
        self.image3_button.setIconSize(QSize(50, 50))
        self.image3_button.clicked.connect(self.aes_enc_dec)

        self.image2_button = QPushButton(self)
        self.image2_button.setStyleSheet(
            "text-align:left;"
        )
        self.image2_button.setText("密钥生成\n用户可生成自身公钥和私钥")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image2_button.setGeometry(300, 530, 270, 100)
        self.image2_button.setIcon(QIcon('./IMG/image4.png'))
        self.image2_button.setIconSize(QSize(50, 50))
        self.image2_button.clicked.connect(self.key_gen)

        self.image4_button = QPushButton(self)
        self.image4_button.setStyleSheet(
            "text-align:left;"
        )
        self.image4_button.setText("密钥协商\n利用对象公钥生成挑战")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image4_button.setGeometry(300, 650, 270, 100)
        self.image4_button.setIcon(QIcon('./IMG/iamge2.png'))
        self.image4_button.setIconSize(QSize(50, 50))
        self.image4_button.clicked.connect(self.c_gen)

        self.image5_button = QPushButton(self)
        self.image5_button.setStyleSheet(
            "text-align:left;"
        )
        self.image5_button.setText("密钥计算\n利用私钥计算共享密钥")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image5_button.setGeometry(300, 770, 270, 100)
        self.image5_button.setIcon(QIcon('./IMG/image2.png'))
        self.image5_button.setIconSize(QSize(50, 50))
        self.image5_button.clicked.connect(self.shared_key_gen)

        self.image6_button = QPushButton(self)
        self.image6_button.setStyleSheet(
            "text-align:left;"
        )
        self.image6_button.setText("秘密分发\n基于Shamir秘密共享实现分发")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image6_button.setGeometry(610, 650, 270, 100)
        self.image6_button.setIcon(QIcon('./IMG/image3.png'))
        self.image6_button.setIconSize(QSize(50, 50))
        self.image6_button.clicked.connect(self.generate_shares)

        self.image7_button = QPushButton(self)
        self.image7_button.setStyleSheet(
            "text-align:left;"
        )
        self.image7_button.setText("秘密重构\n基于Lagrange插值重构秘密")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image7_button.setGeometry(610, 770, 270, 100)
        self.image7_button.setIcon(QIcon('./IMG/image1(1).png'))
        self.image7_button.setIconSize(QSize(50, 50))
        self.image7_button.clicked.connect(self.construct_secret)

        self.image8_button = QPushButton(self)
        self.image8_button.setStyleSheet(
            "text-align:left;"
        )
        self.image8_button.setText("秘密验证\n基于Feldman方案验证秘密")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image8_button.setGeometry(920, 530, 270, 100)
        self.image8_button.setIcon(QIcon('./IMG/image5.png'))
        self.image8_button.setIconSize(QSize(50, 50))
        self.image8_button.clicked.connect(self.verify)

        self.image9_button = QPushButton(self)
        self.image9_button.setStyleSheet(
            "text-align:left;"
        )
        self.image9_button.setText("信息传输\n实现多方实时通信")
        # self.image2_button.setFont(QFont("Roman times", 10))
        self.image9_button.setGeometry(920, 650, 270, 100)
        self.image9_button.setIcon(QIcon('./IMG/image6.png'))
        self.image9_button.setIconSize(QSize(50, 50))
        self.image9_button.clicked.connect(self.begin_communicate)

    def add_line(self):
        self.target_edit = QPlainTextEdit(self)
        self.target_edit.setFixedSize(700,200)
        self.target_edit.move(300,700)
        self.target_edit.setLineWrapMode(True)
        self.target_edit.hide()
        self.target_edit.textChanged.connect(self.check_input_func1)

        self.c_edit = QPlainTextEdit(self)
        self.c_edit.setFixedSize(700, 200)
        self.c_edit.move(300, 700)
        self.c_edit.setLineWrapMode(True)
        self.c_edit.hide()
        self.c_edit.textChanged.connect(self.check_input_func2)

        self.sk_edit = QPlainTextEdit(self)
        self.sk_edit.setFixedSize(700, 200)
        self.sk_edit.move(300, 400)
        self.sk_edit.setLineWrapMode(True)
        self.sk_edit.hide()
        self.sk_edit.textChanged.connect(self.check_input_func2)

        self.key_edit = QPlainTextEdit(self)
        self.key_edit.setFixedSize(700, 200)
        self.key_edit.move(300, 700)
        self.key_edit.setLineWrapMode(True)
        self.key_edit.hide()
        self.key_edit.textChanged.connect(self.check_input_func3)

        self.input_edit = QPlainTextEdit(self)
        self.input_edit.setFixedSize(700, 200)
        self.input_edit.move(300, 400)
        self.input_edit.setLineWrapMode(True)
        self.input_edit.hide()
        self.input_edit.textChanged.connect(self.check_input_func3)

        self.num_edit = QPlainTextEdit(self)
        self.num_edit.setFixedSize(350, 40)
        self.num_edit.move(600, 500)
        self.num_edit.setLineWrapMode(True)
        self.num_edit.hide()
        self.num_edit.textChanged.connect(self.check_input_func4)

        self.threshold_edit = QPlainTextEdit(self)
        self.threshold_edit.setFixedSize(350, 40)
        self.threshold_edit.move(600, 600)
        self.threshold_edit.setLineWrapMode(True)
        self.threshold_edit.hide()
        self.threshold_edit.textChanged.connect(self.check_input_func4)

        self.input2_edit = QPlainTextEdit(self)
        self.input2_edit.setFixedSize(350, 40)
        self.input2_edit.move(600, 700)
        self.input2_edit.setLineWrapMode(True)
        self.input2_edit.hide()
        self.input2_edit.textChanged.connect(self.check_input_func4)

        self.p_edit = QPlainTextEdit(self)
        self.p_edit.setFixedSize(350, 40)
        self.p_edit.move(600, 800)
        self.p_edit.setLineWrapMode(True)
        self.p_edit.hide()
        self.p_edit.textChanged.connect(self.check_input_func4)

        self.g_edit = QPlainTextEdit(self)
        self.g_edit.setFixedSize(350, 40)
        self.g_edit.move(600, 400)
        self.g_edit.setLineWrapMode(True)
        self.g_edit.hide()
        self.g_edit.textChanged.connect(self.check_input_func4)

        self.input3_edit = QPlainTextEdit(self)
        self.input3_edit.setFixedSize(350, 40)
        self.input3_edit.move(600, 700)
        self.input3_edit.setLineWrapMode(True)
        self.input3_edit.hide()
        self.input3_edit.textChanged.connect(self.check_input_func5)

        self.p_edit2 = QPlainTextEdit(self)
        self.p_edit2.setFixedSize(350, 40)
        self.p_edit2.move(600, 800)
        self.p_edit2.setLineWrapMode(True)
        self.p_edit2.hide()
        self.p_edit2.textChanged.connect(self.check_input_func5)

        self.input_secret_edit = QPlainTextEdit(self)
        self.input_secret_edit.setFixedSize(350, 40)
        self.input_secret_edit.move(600, 600)
        self.input_secret_edit.setLineWrapMode(True)
        self.input_secret_edit.hide()
        self.input_secret_edit.textChanged.connect(self.check_input_func6)

        self.guarantee_edit = QPlainTextEdit(self)
        self.guarantee_edit.setFixedSize(350, 40)
        self.guarantee_edit.move(600, 700)
        self.guarantee_edit.setLineWrapMode(True)
        self.guarantee_edit.hide()
        self.guarantee_edit.textChanged.connect(self.check_input_func6)

        self.g_edit2 = QPlainTextEdit(self)
        self.g_edit2.setFixedSize(350, 40)
        self.g_edit2.move(600, 500)
        self.g_edit2.setLineWrapMode(True)
        self.g_edit2.hide()
        self.g_edit2.textChanged.connect(self.check_input_func6)

        self.p_edit3 = QPlainTextEdit(self)
        self.p_edit3.setFixedSize(350, 40)
        self.p_edit3.move(600, 800)
        self.p_edit3.setLineWrapMode(True)
        self.p_edit3.hide()
        self.p_edit3.textChanged.connect(self.check_input_func6)

    def add_combobox(self):
        self.choice = QComboBox(self)
        self.choice.addItem("AES加密")
        self.choice.addItem("AES解密")
        self.choice.move(1100,750)
        self.choice.hide()

        self.choice2 = QComboBox(self)
        self.choice2.addItem("加法")
        self.choice2.addItem("乘法")
        self.choice2.move(1100, 750)
        self.choice2.hide()

    def add_picture_label(self):
        pix = QPixmap('./IMG/user_image.png')

        lb1 = QLabel(self)
        lb1.setGeometry(0, 0, 60, 60)
        lb1.setStyleSheet("border: no border")
        lb1.setPixmap(pix)

    def to_introduction(self):
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: white;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.p_edit2.hide()
        self.input3_edit.hide()
        self.gen_button6.hide()
        self.image2_button.show()
        self.image3_button.show()
        self.image4_button.show()
        self.image5_button.show()
        self.image6_button.show()
        self.image7_button.show()
        self.function_label.show()
        self.output3_area.hide()
        self.gen_button5.hide()
        self.p_edit.hide()
        self.p_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.secret_label.hide()
        self.input2_edit.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.choice2.hide()
        self.gen_button4.hide()
        self.output_area.hide()
        self.result_label.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.input_edit.hide()
        self.key_edit.hide()
        self.gen_button3.hide()
        self.choice.hide()
        self.shared_key_area.hide()
        self.calculate_key_label.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.c_edit.hide()
        self.sk_edit.hide()
        self.gen_button2.hide()
        self.input_pk_label.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.challenge_area.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.target_edit.hide()

        self.introduction_title.show()
        self.frame.show()
        self.image1_button.show()
        self.image8_button.show()
        self.image9_button.show()

    def key_gen(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: white;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.p_edit2.hide()
        self.input3_edit.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.output3_area.hide()
        self.gen_button5.hide()
        self.p_edit.hide()
        self.p_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.secret_label.hide()
        self.input2_edit.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.choice2.hide()
        self.gen_button4.hide()
        self.output_area.hide()
        self.result_label.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.input_edit.hide()
        self.key_edit.hide()
        self.gen_button3.hide()
        self.choice.hide()
        self.shared_key_area.hide()
        self.calculate_key_label.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.c_edit.hide()
        self.sk_edit.hide()
        self.gen_button2.hide()
        self.input_pk_label.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.challenge_area.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.target_edit.hide()

        self.pk_text_label.show()
        self.pk_scroll_area.show()
        self.sk_text_label.show()
        self.sk_scroll_area.show()
        self.gen_button6.show()

    def gen6(self):
        pk, sk = Kyber512.keygen()
        pk = pk.hex()
        sk = sk.hex()
        self.public_key_label.setText(str(pk))
        self.secret_key_label.setText(str(sk))
        self.database.updata_public_key(self.username, pk)

    def c_gen(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: white;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.p_edit2.hide()
        self.input3_edit.hide()
        self.gen_button6.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.output3_area.hide()
        self.gen_button5.hide()
        self.p_edit.hide()
        self.p_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.secret_label.hide()
        self.input2_edit.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.choice2.hide()
        self.gen_button4.hide()
        self.output_area.hide()
        self.result_label.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.input_edit.hide()
        self.key_edit.hide()
        self.gen_button3.hide()
        self.choice.hide()
        self.shared_key_area.hide()
        self.calculate_key_label.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.c_edit.hide()
        self.sk_edit.hide()
        self.gen_button2.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()

        self.target_edit.show()
        self.c_label.show()
        self.gen_button1.show()
        self.challenge_area.show()
        self.k_label.show()
        self.key_area.show()
        self.input_pk_label.show()

    def gen1(self):
        try:
            pk = self.target_edit.toPlainText()
            pk = bytes.fromhex(pk)
            self.target_edit.clear()
            c, key = Kyber512.enc(pk)
            c=c.hex()
            key=key.hex()
            self.challenge_label.setText(c)
            self.key_label.setText(key)
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))

    def check_input_func1(self):
        if self.target_edit.toPlainText():
            self.gen_button1.setEnabled(True)
        else:
            self.gen_button1.setEnabled(False)

    def shared_key_gen(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: white;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.p_edit2.hide()
        self.input3_edit.hide()
        self.gen_button6.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.output3_area.hide()
        self.gen_button5.hide()
        self.p_edit.hide()
        self.p_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.secret_label.hide()
        self.input2_edit.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.choice2.hide()
        self.gen_button4.hide()
        self.output_area.hide()
        self.result_label.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.input_edit.hide()
        self.key_edit.hide()
        self.gen_button3.hide()
        self.choice.hide()
        self.gen_button2.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.target_edit.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.challenge_area.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.input_pk_label.hide()

        self.gen_button2.show()
        self.sk_edit.show()
        self.c_edit.show()
        self.input_sk_label.show()
        self.input_c_label.show()
        self.calculate_key_label.show()
        self.shared_key_area.show()

    def check_input_func2(self):
        if self.sk_edit.toPlainText() and self.c_edit.toPlainText():
            self.gen_button2.setEnabled(True)
        else:
            self.gen_button2.setEnabled(False)

    def gen2(self):
        try:
            sk = self.sk_edit.toPlainText()
            c = self.c_edit.toPlainText()

            sk = bytes.fromhex(sk)
            c = bytes.fromhex(c)

            self.sk_edit.clear()
            self.c_edit.clear()

            dec = Kyber512.dec(c, sk)
            dec = dec.hex()
            self.shared_key_label.setText(dec)
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))

    def aes_enc_dec(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: white;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.p_edit2.hide()
        self.input3_edit.hide()
        self.gen_button6.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.output3_area.hide()
        self.gen_button5.hide()
        self.p_edit.hide()
        self.p_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.secret_label.hide()
        self.input2_edit.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.choice2.hide()
        self.gen_button4.hide()
        self.choice.hide()
        self.gen_button2.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.target_edit.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.challenge_area.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.input_pk_label.hide()
        self.gen_button2.hide()
        self.sk_edit.hide()
        self.c_edit.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.calculate_key_label.hide()
        self.shared_key_area.hide()

        self.choice.show()
        self.gen_button3.show()
        self.key_edit.show()
        self.input_edit.show()
        self.input_label.show()
        self.input_key_label.show()
        self.result_label.show()
        self.output_area.show()

    def check_input_func3(self):
        if self.input_edit.toPlainText() and self.key_edit.toPlainText():
            self.gen_button3.setEnabled(True)
        else:
            self.gen_button3.setEnabled(False)

    def gen3(self):
        try:
            key = self.key_edit.toPlainText()
            message = self.input_edit.toPlainText()
            self.key_edit.clear()
            self.input_edit.clear()
            select_value = self.choice.currentText()
            if(select_value == "AES加密"):
                output = AES_CBC.AES_CBC_enc(message , key)
            elif(select_value == "AES解密"):
                output = AES_CBC.AES_CBC_dec(message, key)
            self.output_label.setText(output)
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))

    def generate_shares(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: white;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.p_edit2.hide()
        self.input3_edit.hide()
        self.gen_button6.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.output3_area.hide()
        self.gen_button5.hide()
        self.gen_button4.hide()
        self.choice.hide()
        self.gen_button2.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.target_edit.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.challenge_area.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.input_pk_label.hide()
        self.gen_button2.hide()
        self.sk_edit.hide()
        self.c_edit.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.calculate_key_label.hide()
        self.shared_key_area.hide()
        self.choice.hide()
        self.gen_button3.hide()
        self.key_edit.hide()
        self.input_edit.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.result_label.hide()
        self.output_area.hide()

        self.gen_button4.show()
        self.choice2.show()
        self.input2_edit.show()
        self.threshold_edit.show()
        self.num_edit.show()
        self.num_label.show()
        self.threshold_label.show()
        self.secret_label.show()
        self.result2_label.show()
        self.output2_area.show()
        self.p_edit.show()
        self.p_label.show()
        self.g_edit.show()
        self.g_label.show()

    def check_input_func4(self):
        if self.num_edit.toPlainText() and self.threshold_edit.toPlainText() and self.input2_edit.toPlainText() and self.p_edit.toPlainText() and self.g_edit.toPlainText():
            self.gen_button4.setEnabled(True)
        else:
            self.gen_button4.setEnabled(False)

    def gen4(self):
        try:
            threshold = int(self.threshold_edit.toPlainText())
            num_shares = int(self.num_edit.toPlainText())
            secret = int(self.input2_edit.toPlainText())
            p = int(self.p_edit.toPlainText())
            g = int(self.g_edit.toPlainText())

            self.threshold_edit.clear()
            self.num_edit.clear()
            self.p_edit.clear()
            self.input2_edit.clear()
            self.g_edit.clear()

            select_value = self.choice2.currentText()
            if (select_value == "加法"):
                shares, verify = gen_shares.generate_shares(secret, num_shares, threshold, p, g)
            elif(select_value == "乘法"):
                shares, verify = multiply.generate_shares(secret, num_shares, threshold, p, g)
            self.output2_label.setText("生成的分片:"+str(shares)+'\n'+"生成的承诺:"+str(verify))
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))

    def construct_secret(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.p_edit3.hide()
        self.g_edit2.hide()
        self.g_label2.hide()
        self.guarantee_label.hide()
        self.guarantee_edit.hide()
        self.input_secret_label.hide()
        self.input_secret_edit.hide()
        self.gen_button7.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: white;"  # 设置背景色，可选
                                              "}"
                                              )
        self.gen_button6.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.gen_button4.hide()
        self.choice.hide()
        self.gen_button2.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.target_edit.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.challenge_area.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.input_pk_label.hide()
        self.gen_button2.hide()
        self.sk_edit.hide()
        self.c_edit.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.calculate_key_label.hide()
        self.shared_key_area.hide()
        self.choice.hide()
        self.gen_button3.hide()
        self.key_edit.hide()
        self.input_edit.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.result_label.hide()
        self.output_area.hide()
        self.gen_button4.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()

        self.secret_label.show()
        self.input2_edit.hide()
        self.result2_label.show()
        self.p_edit.hide()
        self.p_label.show()
        self.choice2.show()
        self.gen_button5.show()
        self.output3_area.show()
        self.p_edit2.show()
        self.input3_edit.show()

    def check_input_func5(self):
        if self.input3_edit.toPlainText() and self.p_edit2.toPlainText():
            self.gen_button5.setEnabled(True)
        else:
            self.gen_button5.setEnabled(False)

    def gen5(self):
        try:
            p = int(self.p_edit2.toPlainText())
            shares = self.input3_edit.toPlainText()

            self.p_edit.clear()
            self.input2_edit.clear()

            list_data = ast.literal_eval(shares)
            result = gen_shares.reconstruct_secret(list_data , p)
            select_value = self.choice2.currentText()
            if (select_value == "加法"):
                self.output3_label.setText("模p加法结果为:"+str(result))
            if (select_value == "乘法"):
                self.output3_label.setText("模p乘法结果为:"+str(result))
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))

    def begin_communicate(self):
        try:
            root = Tk()
            Main = client.ChatUI(root)
            Main.chat(self.username)
            root.mainloop()
            #root = Tk()
            #Main = client.ChatUI(root)
            #Login(Register, Main.chat, root)
            #root.mainloop()
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))

    def verify(self):
        self.image8_button.hide()
        self.image9_button.hide()
        self.g_edit.hide()
        self.g_label.hide()
        self.introduction_pushbutton.setStyleSheet("QPushButton {"
                                                   "border: none;"  # 移除边框
                                                   "text-align:left;"
                                                   "background-color: #F5FFFF;"  # 设置背景色，可选
                                                   "}"
                                                   )
        self.key_gen_pushbutton.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.c_enc_gen_pushbutton.setStyleSheet("QPushButton {"
                                                "text-align:left;"
                                                "border: none;"  # 移除边框
                                                "background-color: #F5FFFF;"  # 设置背景色，可选
                                                "}"
                                                )
        self.shared_key_pushbutton.setStyleSheet("QPushButton {"
                                                 "text-align:left;"
                                                 "border: none;"  # 移除边框
                                                 "background-color: #F5FFFF;"  # 设置背景色，可选
                                                 "}"
                                                 )
        self.aes_button.setStyleSheet("QPushButton {"
                                      "text-align:left;"
                                      "border: none;"  # 移除边框
                                      "background-color: #F5FFFF;"  # 设置背景色，可选
                                      "}"
                                      )
        self.shares_button.setStyleSheet("QPushButton {"
                                         "border: none;"  # 移除边框
                                         "text-align:left;"
                                         "background-color: #F5FFFF;"  # 设置背景色，可选
                                         "}"
                                         )
        self.reconstruct_button.setStyleSheet("QPushButton {"
                                              "border: none;"  # 移除边框
                                              "text-align:left;"
                                              "background-color: #F5FFFF;"  # 设置背景色，可选
                                              "}"
                                              )
        self.gen_button6.hide()
        self.image2_button.hide()
        self.image3_button.hide()
        self.image4_button.hide()
        self.image5_button.hide()
        self.image6_button.hide()
        self.image7_button.hide()
        self.function_label.hide()
        self.gen_button4.hide()
        self.choice.hide()
        self.gen_button2.hide()
        self.introduction_title.hide()
        self.frame.hide()
        self.image1_button.hide()
        self.pk_text_label.hide()
        self.pk_scroll_area.hide()
        self.sk_text_label.hide()
        self.sk_scroll_area.hide()
        self.target_edit.hide()
        self.c_label.hide()
        self.gen_button1.hide()
        self.challenge_area.hide()
        self.k_label.hide()
        self.key_area.hide()
        self.input_pk_label.hide()
        self.gen_button2.hide()
        self.sk_edit.hide()
        self.c_edit.hide()
        self.input_sk_label.hide()
        self.input_c_label.hide()
        self.calculate_key_label.hide()
        self.shared_key_area.hide()
        self.choice.hide()
        self.gen_button3.hide()
        self.key_edit.hide()
        self.input_edit.hide()
        self.input_label.hide()
        self.input_key_label.hide()
        self.result_label.hide()
        self.output_area.hide()
        self.gen_button4.hide()
        self.threshold_edit.hide()
        self.num_edit.hide()
        self.num_label.hide()
        self.threshold_label.hide()
        self.result2_label.hide()
        self.output2_area.hide()

        self.secret_label.hide()
        self.input2_edit.hide()
        self.result2_label.show()
        self.p_edit.hide()
        self.p_label.show()
        self.choice2.hide()
        self.gen_button5.hide()
        self.output3_area.show()
        self.p_edit2.hide()
        self.input3_edit.hide()

        self.g_edit2.show()
        self.g_label2.show()
        self.guarantee_label.show()
        self.guarantee_edit.show()
        self.input_secret_label.show()
        self.input_secret_edit.show()
        self.gen_button7.show()
        self.p_edit3.show()

    def check_input_func6(self):
        if self.g_edit2.toPlainText() and self.guarantee_edit.toPlainText() and self.input_secret_edit.toPlainText() and self.p_edit3.toPlainText():
            self.gen_button7.setEnabled(True)
        else:
            self.gen_button7.setEnabled(False)

    def gen7(self):
        try:
            g = int(self.g_edit2.toPlainText())
            p = int(self.p_edit3.toPlainText())
            guarantee = self.guarantee_edit.toPlainText()
            secret = self.input_secret_edit.toPlainText()

            self.g_edit2.clear()
            self.guarantee_edit.clear()
            self.input_secret_edit.clear()
            self.p_edit3.clear()

            guarantee_list = ast.literal_eval(guarantee)
            secret_list = ast.literal_eval(secret)
            verify1 = pow(g, secret_list[1], p)
            print(verify1)
            verify2 = 1
            for i in range(len(guarantee_list)):
                verify2 = (verify2 * pow(guarantee_list[i], pow(secret_list[0], i), p))% p
            print(verify2)
            if(verify1 == verify2):
                self.output3_label.setText("秘密是正确的")
            else:
                self.output3_label.setText("秘密不正确，该用户可能不可信！")
        except Exception as e:
            # 捕获异常并显示错误消息
            QMessageBox.critical(self, 'Error', str(e))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Main("baymax")
    window.show()
    sys.exit(app.exec_())
