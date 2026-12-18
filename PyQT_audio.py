import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QPushButton
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput

GLOBAL_STYLE = """
QWidget {
    color: #cdd6f4;
    font-family: "Segoe UI", sans-serif;
    font-size: 14px;
}

QLabel {
    font-size: 20px;
}
"""

MUSIC_FOALDER = 'music/'
MUSIC_LINKS = [
               'Alan Jackson - A Holly Jolly Christmas (OST Один Дома)',
               'Bing Crosby - I Wish You A Merry Christmas',
               'Wham! - Last Christmas',
               'лампабикт - рассуди их зимой',
               'Элли на маковом поле - не опускай рук'
               ]
MUSIC_FORMAT = '.mp3'

def play_music():
    player.setSource(QUrl.fromLocalFile(MUSIC_FOALDER + MUSIC_LINKS[0] + MUSIC_FORMAT))
    player.play()

def go_audio():
    main_label.deleteLater()
    button_go_audio.deleteLater()
    button_settings.deleteLater()

    name_of_music = QLabel(MUSIC_LINKS[0], parent = window)
    name_of_music.move(520, 200)
    name_of_music.show()

    play_music_button = QPushButton('Играй музыка!', parent = window)
    play_music_button.move(680, 320)
    play_music_button.clicked.connect(play_music)
    play_music_button.show()

def go_settings():
    main_label.deleteLater()
    button_go_audio.deleteLater()
    button_settings.deleteLater()

    setting_text = QLabel('Прошу простить, но настройки еще не готовы!', parent = window)
    setting_text.move(520, 400)
    setting_text.show()

app = QApplication(sys.argv)
app.setStyleSheet(GLOBAL_STYLE)

screen_geometry = app.primaryScreen().availableGeometry()

window = QWidget()
window.setWindowTitle('Аудиоплеер')
window.setFixedSize(screen_geometry.width(), screen_geometry.height())

player = QMediaPlayer()
audio_outpout = QAudioOutput()
player.setAudioOutput(audio_outpout)

main_label = QLabel("Благодарю за скачивание моего аудиоплеера!", parent = window)
main_label.move(580, 200)

button_go_audio = QPushButton('Перейти к плееру', parent = window)
button_go_audio.move(680, 320)
button_go_audio.clicked.connect(go_audio)

button_settings = QPushButton('Настройки', parent = window)
button_settings.move(705, 370)
button_settings.clicked.connect(go_settings)

window.show()

sys.exit(app.exec())