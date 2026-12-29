import ctypes
import io
import itertools
import json
import logging
import os
import sys
import threading
from datetime import datetime

import keyboard
import keyring
import pyautogui
import telebot
from google import genai
from google.genai import types
from keyring.errors import PasswordDeleteError
from PyQt5 import QtCore, QtGui, QtWidgets

PathMainDir = r"C:\MainDir"
Answers = r"c:\MainDir\Answers.txt"
Setting = r"C:\MainDir\Setting.json"
LogFile = r"C:\MainDir\File.log"

ServiceName = "Helper"

BytesImg = None
ScreenshotEvent = threading.Event()

InputLangFowrd = 0x0002
LangRequest = 0x0050

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | [%(levelname)s] | %(message)s",
    encoding="utf-8",
    filemode="a",
    filename=r"C:\MainDir\File.log"
)
logging.info("BasicConfig logging seted")

models = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
ModelCycle = itertools.cycle(models)
CurrentModel = next(ModelCycle)

thLevels = ["HIGH", "MEDIUM", "LOW"]
LevelsCycle = itertools.cycle(thLevels)
CurrentLevel = next(LevelsCycle)

try:
    with open(Setting, "r", encoding="utf-8") as file:
        logging.info(f"read {Setting}")
        Data = json.load(file)
        Prompt = Data["LLM"]['PROMPT']

        SMALL_WIDTH = Data['QtSetting']['SMALL']['WIDTH']
        SMALL_HEIGHT = Data['QtSetting']['SMALL']['HEIGHT']
        SMALL_X = Data['QtSetting']['SMALL']['X_SMALL']
        SMALL_Y = Data['QtSetting']['SMALL']['Y_SMALL']

        BIG_WIDTH = Data['QtSetting']['BIG']['WIDTH']
        BIG_HEIGHT = Data['QtSetting']['BIG']['HEIGHT']
        BIG_X = Data['QtSetting']['BIG']['X_BIG']
        BIG_Y = Data['QtSetting']['BIG']['Y_BIG']

        KeyScreenshot = Data['HOTKEYS']['SCREENSHOT']
        KeySwitch = Data['HOTKEYS']['SWITCH']
        KeyExit = Data['HOTKEYS']['EXIT']
        KeySendTG = Data['HOTKEYS']['SENDTG']
        KeySwitchModel = Data['HOTKEYS']['SWITCH_MODEL']
        KeySwitchTHINK_LEVEL = Data['HOTKEYS']['SWITCH_LEVEL']
        KeySmall = Data['HOTKEYS']['OPEN_SMALL']
        KeyBig = Data['HOTKEYS']['OPEN_BIG']

        KeyUpSmall = Data['HOTKEYS']['UP_SMALL']
        KeyDownSmall = Data['HOTKEYS']['DOWN_SMALL']
        KeyLeftSmall = Data['HOTKEYS']['LEFT_SMALL']
        KeyRightSmall = Data['HOTKEYS']['RIGHT_SMALL']
        KeyIncreaseWidthSmall = Data['HOTKEYS']['INCREASE_WIDTH_SMALL']
        KeyDescreaseWidthSmall = Data['HOTKEYS']['DESCREASE_WIDTH_SMALL']
        KeyIncreaseHeightSmall = Data['HOTKEYS']['INCREASE_HEIGHT_SMALL']
        KeyDescreaseHeightSmall = Data['HOTKEYS']['DESCREASE_HEIGHT_SMALL']
        KeyUpBig = Data['HOTKEYS']['UP_BIG']
        KeyDownBig = Data['HOTKEYS']['DOWN_BIG']
        KeyLeftBig = Data['HOTKEYS']['LEFT_BIG']
        KeyRightBig = Data['HOTKEYS']['RIGHT_BIG']
        KeyIncreaseWidthBig = Data['HOTKEYS']['INCREASE_WIDTH_BIG']
        KeyDescreaseWidthBig = Data['HOTKEYS']['DESCREASE_WIDTH_BIG']
        KeyIncreaseHeightBig = Data['HOTKEYS']['INCREASE_HEIGHT_BIG']
        KeyDescreaseHeightBig = Data['HOTKEYS']['DESCREASE_HEIGHT_BIG']

        CaptionForTgMSG = Data['OTHER']['CAPTION']
except KeyError as keyerr:
    logging.error(keyerr)
    print(keyerr)

API_KEY = keyring.get_password(ServiceName, "API_KEY")
BOT_TOKEN = keyring.get_password(ServiceName, "BOT_TOKEN")
USER_ID = keyring.get_password(ServiceName, "MY_ID")

def SendToTelegram():
    logging.info("call func SEND TO TELEGRAM")
    try:
        bot = telebot.TeleBot(token=BOT_TOKEN)

        with open(LogFile, "rb") as FileLog:
            bot.send_document(USER_ID, FileLog, caption=None)
        with open(Setting, "rb") as FileSetting:
            bot.send_document(USER_ID, FileSetting, caption=CaptionForTgMSG)
    except Exception as err:
        print(err)

def CloseCmd():
    KeysForDelete = ["API_KEY", "BOT_TOKEN", "USER_ID"]
    for key in KeysForDelete:
        try:
            keyring.delete_password(ServiceName, key)
            logging.info(f"func: CloseCmd | delete: {key}")
        except PasswordDeleteError as pswdelerr:
            logging.error(f"func: CloseCmd | {pswdelerr}")
    logging.info("call func CLOSE CMD")
    os._exit(0)

def CheangeLang():
    logging.info("call func CheangeLang")
    user32 = ctypes.WinDLL('user32', use_last_error=True)
    hwnd = user32.GetForegroundWindow()
    user32.PostMessageW(hwnd, LangRequest, InputLangFowrd, 0)

def screenshot():
    logging.info("call func SCREENSHOT")
    global BytesImg
    img = pyautogui.screenshot()
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    BytesImg = buffer.getvalue()
    ScreenshotEvent.set()

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.setWindowTitle("ㅤ")
        MainWindow.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.FramelessWindowHint | QtCore.Qt.Tool)
        MainWindow.setAttribute(QtCore.Qt.WA_ShowWithoutActivating, True)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        layout = QtWidgets.QVBoxLayout(self.centralwidget)
        layout.setContentsMargins(6, 6, 6, 6)

        self.MainLabel = QtWidgets.QLabel(self.centralwidget)
        self.MainLabel.setObjectName("MainLabel")
        self.MainLabel.setWordWrap(True)
        self.MainLabel.setStyleSheet("background-color: #FFFFFF") # you can change it to match your background color
        self.centralwidget.setStyleSheet("background-color: #FFFFFF")
        layout.addWidget(self.MainLabel)

        MainWindow.setCentralWidget(self.centralwidget)

class Bridge(QtCore.QObject):
    Togle = QtCore.pyqtSignal()
    SetText = QtCore.pyqtSignal(str)
    CloseWin = QtCore.pyqtSignal()

client = genai.Client(api_key=API_KEY) # init client for LLM
logging.info(f"init client | API")

app = QtWidgets.QApplication(sys.argv) # init engine GUI
app.setQuitOnLastWindowClosed(False)
MainWindow = QtWidgets.QMainWindow() # init main window
ui = Ui_MainWindow()
ui.setupUi(MainWindow)
bridge = Bridge()

smallPressed = False
WatchEnabledSmall = True

bigPressed = False
WatchEnabledBig = True

def SwitchModel(): # DEFAULT MODEL IT IS: DATA | MODEL: gemini-3.5-flash-lite, other gemini-3.1-flash-lite
    global CurrentModel
    CurrentModel = next(ModelCycle)
    with open(Setting, "r", encoding="utf-8") as SettingFile:
        text = json.load(SettingFile)
        SettingFile.close()
    text['LLM']['MODEL'] = CurrentModel
    with open(Setting, "w", encoding="utf-8") as SettingFile:
        json.dump(text, SettingFile, ensure_ascii=False, indent=4)
        SettingFile.close()
    return CurrentModel

def SwitchThinkLevel(): # DEFAULT LEVEL IT IS HIGH, OTHER: MEDIUM, LOW
    global CurrentLevel
    CurrentLevel = next(LevelsCycle)
    with open(Setting, "r", encoding="utf-8") as SettingFile:
        text = json.load(SettingFile)
        SettingFile.close()
    text['LLM']['THINKING_LEVEL'] = CurrentLevel
    with open(Setting, "w", encoding="utf-8") as SettingFile:
        json.dump(text, SettingFile, ensure_ascii=False, indent=4)
        SettingFile.close()
    return CurrentLevel

def ShowAnswer(): #SHOW SMALL WINDOW, inserts the answer and displays a window while pressed HOTKEYRS: OPEN_SMALL
    try:
        with open(Answers, "r", encoding="utf-8") as f:
            ui.MainLabel.setText(f.read())
    except FileNotFoundError as fnerr:
        ui.MainLabel.setText(f"ERR | FILE NOT FOUND | {fnerr}")
    MainWindow.setFixedSize(SMALL_WIDTH, SMALL_HEIGHT)
    MainWindow.move(SMALL_X, SMALL_Y)
    MainWindow.show()
    MainWindow.raise_()

def ShowBigAnswer(): #SHOW BIG WINDOW, inserts the answer and displays a window while pressed HOTKEYRS: OPEN_BIG
    try:
        with open(Answers, "r", encoding="utf-8") as f:
            text = f.read()
            ui.MainLabel.setText(f"{CurrentModel} | {CurrentLevel}\n{text}")
    except FileNotFoundError as fnerr:
        ui.MainLabel.setText(f"ERR | FILE NOT FOUND | {fnerr}")
    MainWindow.setFixedSize(BIG_WIDTH, BIG_HEIGHT)
    MainWindow.move(BIG_X, BIG_Y)
    MainWindow.show()
    MainWindow.raise_()

def Window():
    global smallPressed, bigPressed
    pressedS = WatchEnabledSmall and keyboard.is_pressed(KeySmall)
    pressedB = WatchEnabledBig and keyboard.is_pressed(KeyBig)

    if pressedS and not smallPressed:
        ShowAnswer()
    elif not pressedS and smallPressed:
        MainWindow.hide()

    if pressedB and not bigPressed:
        ShowBigAnswer()
    elif not pressedB and bigPressed:
        MainWindow.hide()

    smallPressed = pressedS
    bigPressed = pressedB

def ToggleWatch():
    global WatchEnabledSmall, WatchEnabledBig
    WatchEnabledSmall = not WatchEnabledSmall
    if not WatchEnabledSmall:
        MainWindow.hide()
    WatchEnabledBig = not WatchEnabledBig
    if not WatchEnabledBig:
        MainWindow.hide()

def CloseMainWindow():
    MainWindow.hide()

                    
def CheangeWindow(Action: str, Size: str, NameInSettings: str, VarName: str):
    if Action == "+":
        globals()[VarName] += 10
    else:
        if globals()[VarName] <= 10:
            print("ХУЙНЯ")
            return
        else:
            globals()[VarName] -= 10

    with open(Setting, "r", encoding="utf-8") as file:
        QtConfig = json.load(file)
    QtConfig['QtSetting'][Size][NameInSettings] = globals()[VarName]
    with open(Setting, "w", encoding="utf-8") as file:
        json.dump(QtConfig, file, ensure_ascii=False, indent=4)
        file.close()

bridge.CloseWin.connect(CloseMainWindow)
bridge.Togle.connect(ToggleWatch)
bridge.SetText.connect(ui.MainLabel.setText)

timer = QtCore.QTimer()
timer.setInterval(30)
timer.timeout.connect(Window)
timer.start()

configReq = types.GenerateContentConfig(
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    thinking_config=types.ThinkingConfig(
        thinking_level=CurrentLevel
    ),
    http_options=types.HttpOptions(timeout=15000)
)

def Main():
    while True: #FUNC WAIT A HOTKEYTS: SCREENSHOT, AND SEND RESOPONS TO LLM MODEL
        ScreenshotEvent.wait()
        ScreenshotEvent.clear()
        TimeStart = datetime.now()
        try:
            logging.info("RESPONSE")
            response = client.models.generate_content(
                model=CurrentModel,
                config=configReq,
                contents=[
                    types.Part.from_bytes(data=BytesImg, mime_type="image/png"),
                    Prompt,
                ],
            )
            TimeEnd = datetime.now()
            ReqTime = TimeEnd - TimeStart
            with open(Answers, "w", encoding="utf-8") as file:
                file.write(response.text)
                file.close()
            CheangeLang() # changing the keyboard layout while replying
            logging.info(f"func: Main | {response.text} WRITED TO {Answers} | model: {CurrentModel} | level: {CurrentLevel}") 
            logging.info(f"func: Main | start: {TimeStart}, end: {TimeEnd}, time REQ: {ReqTime}")
        except Exception as err:
            logging.error(f"func: Main | {CurrentModel}, {CurrentLevel}, {Prompt}| err:{err}")

                        #HOTKEYS
keyboard.add_hotkey(KeyScreenshot, screenshot)
keyboard.add_hotkey(KeySwitch, bridge.Togle.emit)
keyboard.add_hotkey(KeyExit, CloseCmd)
keyboard.add_hotkey(KeySendTG, SendToTelegram)
keyboard.add_hotkey(KeySwitchModel, SwitchModel)
keyboard.add_hotkey(KeySwitchTHINK_LEVEL, SwitchThinkLevel)
                                        #SMALL
keyboard.add_hotkey(KeyUpSmall, lambda: CheangeWindow("-", "SMALL", "Y_SMALL", "SMALL_Y")) # +Y
keyboard.add_hotkey(KeyDownSmall, lambda: CheangeWindow("+", "SMALL", "Y_SMALL", "SMALL_Y")) # -Y
keyboard.add_hotkey(KeyLeftSmall, lambda: CheangeWindow("-", "SMALL", "X_SMALL", "SMALL_X")) # -X
keyboard.add_hotkey(KeyRightSmall, lambda: CheangeWindow("+", "SMALL", "X_SMALL", "SMALL_X")) # +X

keyboard.add_hotkey(KeyIncreaseWidthSmall, lambda: CheangeWindow("-", "SMALL", "WIDTH", "SMALL_WIDTH")) # +W
keyboard.add_hotkey(KeyDescreaseWidthSmall, lambda: CheangeWindow("+", "SMALL", "WIDTH", "SMALL_WIDTH")) # -W
keyboard.add_hotkey(KeyIncreaseHeightSmall, lambda: CheangeWindow("+", "SMALL", "HEIGHT", "SMALL_HEIGHT")) # +H
keyboard.add_hotkey(KeyDescreaseHeightSmall, lambda: CheangeWindow("-", "SMALL", "HEIGHT", "SMALL_HEIGHT")) # -H
                                        #BIG
keyboard.add_hotkey(KeyUpBig, lambda: CheangeWindow("-", "BIG", "Y_BIG", "BIG_Y")) # +Y
keyboard.add_hotkey(KeyDownBig, lambda: CheangeWindow("+", "BIG", "Y_BIG", "BIG_Y")) # -Y
keyboard.add_hotkey(KeyLeftBig, lambda: CheangeWindow("-", "BIG", "X_BIG", "BIG_X")) # -X
keyboard.add_hotkey(KeyRightBig, lambda: CheangeWindow("+", "BIG", "X_BIG", "BIG_X")) # +X

keyboard.add_hotkey(KeyIncreaseWidthBig, lambda: CheangeWindow("-", "BIG", "WIDTH", "BIG_WIDTH")) # +W
keyboard.add_hotkey(KeyDescreaseWidthBig, lambda: CheangeWindow("+", "BIG", "WIDTH", "BIG_WIDTH")) # -W
keyboard.add_hotkey(KeyIncreaseHeightBig, lambda: CheangeWindow("-", "BIG", "HEIGHT", "BIG_HEIGHT")) # +H
keyboard.add_hotkey(KeyDescreaseHeightBig, lambda: CheangeWindow("+", "BIG", "HEIGHT", "BIG_HEIGHT")) # -H

threading.Thread(target=Main, daemon=True).start()
sys.exit(app.exec_())