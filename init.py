import logging
import json
import keyring

from pathlib import Path

PathMainDir = r"C:\MainDir"
Answers = r"C:\MainDir\Answers.txt"
Setting = r"C:\MainDir\Setting.json"
Log = r"C:\MainDir\File.log"

ServiceName = "Helper"

Path(PathMainDir).mkdir(parents=True,exist_ok=True)
with open(Log, "w") as f:
    f.close()
 
logging.basicConfig(          # FUNC | PARAMETRS | ERR
    level=logging.INFO,
    format="%(asctime)s | [%(levelname)s] | %(message)s",
    encoding="utf-8",
    filemode="a",
    filename=r"C:\MainDir\File.log"
)
logging.info(f"func: Create {PathMainDir}")
logging.info(f"func: basicConfig (init) | create {Log}")

Data = {
    "OTHER": {
        "CAPTION": "Files"
    },
    "LLM":{
    "MODEL": "gemini-3.5-flash-lite",
    "THINKING_LEVEL": "HIGH",
    "PROMPT": "відповідь 1 словом (буква або цифра відпрвіді), або виразом, без пояснень і всього іншого"
    },
    "QtSetting": {
        "SMALL": {
            "WIDTH": 30,
            "HEIGHT": 30,
            "X_SMALL": 350,
            "Y_SMALL": 50
        },
        "BIG": {
            "WIDTH": 180,
            "HEIGHT": 100,
            "X_BIG": 350,
            "Y_BIG": 50
        }
    },
    "HOTKEYS": {
        "SCREENSHOT": "q+w",
        "SWITCH": "q+e",
        "EXIT": "q+a",
        "SENDTG": "q+s",
        "SWITCH_LEVEL": "q+f",
        "SWITCH_MODEL": "q+z",
        "OPEN_SMALL": "t",
        "OPEN_BIG": "y",

        "UP_SMALL": "z+up",
        "DOWN_SMALL": "z+down",
        "LEFT_SMALL": "z+left",
        "RIGHT_SMALL": "z+right",
        "INCREASE_WIDTH_SMALL": "x+left",
        "DESCREASE_WIDTH_SMALL": "x+right",
        "INCREASE_HEIGHT_SMALL": "x+up",
        "DESCREASE_HEIGHT_SMALL": "x+down",
        "UP_BIG": "c+up",
        "DOWN_BIG": "c+down",
        "LEFT_BIG": "c+left",
        "RIGHT_BIG": "c+right",
        "INCREASE_WIDTH_BIG": "v+left",
        "DESCREASE_WIDTH_BIG": "v+right",
        "INCREASE_HEIGHT_BIG": "v+up",
        "DESCREASE_HEIGHT_BIG": "v+down",
    }
}

API_KEY = None
BOT_TOKEN = None
MY_ID = None

keyring.set_password(ServiceName, "API_KEY", API_KEY)
keyring.set_password(ServiceName, "BOT_TOKEN", BOT_TOKEN)
keyring.set_password(ServiceName, "MY_ID", MY_ID)
logging.info("func: init/keyring | API KEY, BOT_TOKEN, USER ID --- SETTED TO WINDOWS")

def WriteTxt(PathTxt: str, Text: str | None = None) -> bool:
    try:
        with open(PathTxt, "w", encoding="utf-8") as TextFile:
            if Text == None:
                TextFile.close()
                return True
            else:
                TextFile.write(Text)
                TextFile.close()
                return True
    except Exception as err:
        logging.error(f"func: WriteTxt | {PathTxt}, {Text} | {err}")
        return False

def WriteJson(PathJson: str, Data: dict | None = None) -> bool:
    try:
        with open(PathJson, "w", encoding="utf-8") as JsonFile:
            if Data == None:
                JsonFile.close()
                return True
            else:
                json.dump(Data, JsonFile, ensure_ascii=False, indent=4)
                JsonFile.close()
                return True
    except Exception as err:
        logging.error(f"func: WriteJson | {PathJson}, {Data} | {err}") 
        return False

class Start:
    def CreateAnswers(self):
        WriteTxt(Answers, Text=None)

    def CreateSetting(self):
        WriteJson(Setting, Data)

    def AllConfig(self):
        self.CreateAnswers()
        self.CreateSetting()
        logging.info("func: AllConfig | FINISHED")

obj = Start()
obj.AllConfig()
