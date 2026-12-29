# helper



[ENG](#what-is-this) | [UA](#що-це)


## What is this?

The program is designed for cheating on tests on computers, it works on the principle: *screen capture -> request to neural network -> write to file -> open a small window with the answer.*





Powered by Gemini, defaults to **gemini-3.5-flash-lite**, but has the ability to switch to **gemini-3.1-flash-lite**.

The window opens using 2 keys, by default: small - t, big - y.





It is possible to change the position and size of the window (SMALL, BIG), all this is also done with hotkeys.

There is also a change in the model's reasoning (default is NIGH).

Full functionality:





Screen capture





Switching window mode





Closing the program





Sending files to Telegram





Model switcher





Reasoning level switcher





Opening small/big window with the answer





Full control over the size and position of both windows





>[!NOTE]
>
>All functionality management is located in init.py, in the Data dictionary, you simply change the key values, or work with the standard ones.



## Preparation for building the exe file.

Before compilation, you can choose convenient hotkeys for yourself, everything is located in one dictionary **Data**.

<img width="3680" height="5072" alt="init py" src="https://github.com/user-attachments/assets/5673a5f3-5cae-4e10-8165-eb9add09733e" />




> [!TIP]
>
> Change only the key value, and without extra characters. Examples: **"h", "g+w+t", "esc" and so on.**



And the main thing is setting values to the variables: **API_KEY, BOT_TOKEN, MY_ID (located in init.py lines 80-82, default = None).**

<img width="2080" height="664" alt="init py(1)" src="https://github.com/user-attachments/assets/da41d982-b2c8-4cc1-9aed-6e2d40250f92" />




API_KEY --- API key for your Gemini model.





BOT_TOKEN --- token of your Telegram bot (needed for sending the log file and settings), created and found in Telegram via the bot: @BotFather





MY_ID --- unique numeric identifier of your Telegram account, needed so that the program knows specifically who to send files to at the right time, found via the Telegram bot: @userinfobot





> [!TIP]
>
> Regarding security, the data is stored in the binary file itself, and later in the Windows Credential Manager under the name Helper; if you terminate the program correctly (via the corresponding CloseCmd function, default value "q+a"), all confidential data will be deleted.

## installing dependencies
main.py
**pip install keyboard keyring pyautogui pyTelegramBotAPI google-genai PyQt5**
init.py
**pip install keyring**

## Compilation 

init - file for creating all components for the program to work, after launch it executes from a second to several seconds.





main - the main operating unit, for stealth the --noconsole parameter is mandatory, stays in the background with the default name main, or under the name of your compilation parameter: **--name YOUR NAME**



2 files are compiled with parameters: **--noconsole, --onefile**.

Example of compilation using PyInstaller:
<img width="2332" height="528" alt="compilation" src="https://github.com/user-attachments/assets/303a4235-3af8-40ab-9c57-d7e10bba53b1" />


> [!TIP]
>
> Compilation is performed for 2 files, a separate compilation command for each.



After compilation, a **Dist** folder is created in your directory (if using PyInstaller), which contains 2 exe files that you can already copy to your flash drive.



## Launch

Mandatory launch of init to create all program components.

Then launch main, running in the background and constantly waiting for hotkeys to be pressed.



Example of work. **Default keys**

> [!NOTE]
>
> Screen capture. *"SCREENSHOT": "q+w"*
>
> After capture, automatic request to the neural network.
>
>
>
>
>
> After it answers, the answer is written to the Answers.txt file; to understand when the answer arrives, you must have at least 2 keyboard layouts. When the answer arrives and is written to the file, the layout automatically switches to the next one. That is ENG->UA, UA->ENG.
>
>
>
>
>
> Showing the answer on screen. *"OPEN_SMALL": "y", "OPEN_BIG": "t"*.
>
>
>
> 
>
> Sending to Telegram. *"SENDTH": "q+s"*
>
>
>
>
>
> Terminating the program, closing all processes and deleting API, TOKEN, uID from the system. *"EXIT": "q+a"*


## Що це?
Програма створена для списування тестів на комп'ютерах, працює за принципом: *захват екрану -> запит в нейромережу -> запис в файл -> відкриття маленького вікна з відповіддю.*


Працює на основі Gemini, за замовчуванням працює на **gemini-3.5-flash-lite**, але є можливість перемикати на **gemini-3.1-flash-lite**.
Вікно відкривається за допомогою 2 клавіш, за замовчуванням: маленьке - t, велике - y.


Є можливість зміни розташування та розмірів вікна (SMALL, BIG), все це також робиться гарячими клавішами.
Також є зміна роздуму моделі (за замовчуванням NIGH).
Весь функціонал:


Захват екрану


Перемикання режиму вікна


Закриття програми


Надсилання файлів в телеграм


Перемикач моделі


Перемикач рівня роздуму


Відкриття малого/великого вікна з відповіддю


Повне керування розмірами та  розташуванням обох вікон


>[!NOTE]
>Все управніння функціоналу знаходиться в init.py, в словарі Data, ви просто зміняюєте значення клавіш, або працюєте зі стандартними.

## Підготовка до збірки exe файлу.
Перед компіляцією можна підібрати для себе зручні гарячі клавіші, все знаходиться в одному словарі **Data**.
<img width="3680" height="5072" alt="init py" src="https://github.com/user-attachments/assets/72725d38-eba7-4d79-a991-b65b1c206451" />


> [!TIP]
> Змінювати лише значення ключа, і без зайвих символів. Приклади: **"h", "g+w+t", "esc" і так дальше.**

І основне це задання значень змінним: **API_KEY, BOT_TOKEN, MY_ID (знаходяться в init.py 80-82 рядок, за замовчуванням = None).**
<img width="2080" height="664" alt="init py(1)" src="https://github.com/user-attachments/assets/b04f491d-c5e7-4587-990d-ef4ebd9a4155" />


API_KEY --- API ключ до вашої моделі Gemini.


BOT_TOKEN --- токен вашого бота в телеграмі (потрібно для надсилання лог файлу, та налаштувань), створюється та дізнається в телеграмі в боті: @BotFather


MY_ID --- унікальний числовий ідентифікатор вашого телеграм акаунту, потрібно щоб програма знала кому конкретно надсилати файли в потрібний момент, дізнається в телеграм боті: @userinfobot


> [!TIP]
> На рахунок безпеки, дані зберігаються в самому бінарному файлі, а пізніше в диспетчері облікових даних Windows (Windows Credential Manager), під назвою Helper, якщо завершити програму коректно (через відповідну функцію CloseCmd, значення за замовчуванням "q+a"), всі конфіденційні дані видаляться.

## Встановлення залежностей
main.py
**pip install keyboard keyring pyautogui pyTelegramBotAPI google-genai PyQt5**
init.py
**pip install keyring**

## Компіляція 
init - файл для створення всіх компонентів для роботи програми, після запуску виконується від секунди до декількох секунд.


main - основний пристрій роботи, для непомітності обов'язкова параметр --noconsole, перебуває в фоновому режимі з назвою по замовчуванням main, або під назвою вашого параметру компіляції: **--name ВАША НАЗВА**

2 файли компілюються з параметрами: **--noconsole, --onefile**.
Приклад компіляції за допомогою PyInstaller:
<img width="2332" height="528" alt="compilation" src="https://github.com/user-attachments/assets/fefc3b0a-fd4c-48d5-93f1-e43aa7b93165" />

> [!TIP]
> Компіляція виконується для 2 файлів, для кожного окрема команда компіляції.

Після компіляції в вашій директорії створюється папка **Dist** (якщо це PyInstaller), в якій є 2 exe файли, які вже можна скинути собі на переносний накопичувач.

## Запуск
Обов'язковий запуск init для створення всіх комплектуючих програми.
Після запуск main, робота в фоновому режимі, та постійне очікування натискання гарячих клавіш.

Приклад роботи. **Клавіші за замовчуванням**
> [!NOTE]
> Захват екрану. *"SCREENSHOT": "q+w"*
> Після захвату автоматичний запит в нейромережу.
>
>
> Після того як вона відповіла, відповідь записується в файл Answers.txt, щоб зрозуміти коли прийшла відповідь вам обов'язково необхідно мати мінімум 2 розкладки на клавіатурі. Коли приходиться відповідь, та записується в файл розкладка автоматично міняється на наступну. Тобто ENG->UA, UA-ENG.
>
>
> Показ відповіді на екран. *"OPEN_SMALL: "y", "OPEN_BIG": "t"*.
>
> 
> Надсилання в телеграм. *"SENDTH": "q+s"*
>
>
> Завершення програми, закриття всіх процесів та видалення з системи API, TOKEN, uID. *"EXIT": "q+a"*


[Повернутись на початок](#helper)
