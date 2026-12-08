# 🐍 AI Sunday — Python Basics Project Portal

**Learn Python by building: 25 beginner projects with code you can run in your browser.**

The AI Sunday Python Basics Project Portal is a single web page for people who are just starting Python. Every project starts with what it does and why. Then you open working code, change it, and run it on the spot. Nothing to install, no setup and no account.

> **Purpose → Code → Run.** Learn what a program does, read the code line by line, then run it and make it your own.

---

## 🚀 Open the Portal

| How | What to do |
|---|---|
| 🌐 **Online** | Open the live portal: `https://srinipusuluri.github.io/AI_Sunday_Python_Basics_Project_Portal/` |
| 💻 **Offline** | Download `index.html` and double-click it to open it in any modern browser |

The whole portal is one self-contained `index.html` file, so you can share it, host it anywhere, or use it in a classroom without internet. Projects that call online services need internet, and so does the in-browser runner the first time it loads.

---

## ✨ What's Inside

- **25 independent projects.** Do them in any order. Each one stands alone.
- **Two tabs per project:**
  - **01 · Purpose & Learning:** the goal, what the student types in, what the program outputs, which libraries it uses, and a "What students can learn" list.
  - **02 · Python Code & Run:** a code editor filled in with a working example.
- **In-browser Python runner.** Click **▶ Run this code** to run Python right on the page, powered by [Pyodide](https://pyodide.org/).
- **Sample inputs already filled in.** Every `input()` prompt has a sample answer, so you can run a program on the first click.
- **Commented code.** Each line says whether it uses a *built-in* function, Python *syntax*, or an *imported library*.
- **Reset, Copy and Open in Google Colab** buttons for when you want to start over or move to a full notebook.
- **Teacher challenge** on every project: guess the output before you run it, change one value, and explain what changed.
- **Search** to jump to any project quickly.
- **☼ Light/Dark theme** toggle and a layout that works on phones and tablets.

---

## 📚 The 25 Projects

| # | Project | What you'll build | Libraries |
|:-:|---|---|---|
| 01 | QR Code Generator | Turn a URL or message into a scannable QR code image | `qrcode[pil]` |
| 02 | Password Generator | Make a strong random password from letters, digits and symbols | `random`, `string` (built in) |
| 03 | Calculator | A four-operation calculator using `if / elif / else` | none |
| 04 | Stopwatch | Time the gap between pressing Enter twice | `time` (built in) |
| 05 | Text to Speech | Have the computer read your text aloud | `gTTS` |
| 06 | Speech to Text | Turn a WAV recording into written words | `SpeechRecognition` |
| 07 | Random Color Generator | Generate a random HEX color and a preview swatch | `random`, `IPython` |
| 08 | Dice Simulator | Roll a virtual six-sided die | `random` (built in) |
| 09 | Number Guessing Game | Guess a hidden number and get higher/lower hints | `random` (built in) |
| 10 | Rock Paper Scissors | Play against the computer | `random` (built in) |
| 11 | Expense Tracker | Record expenses and total them up | none |
| 12 | To-Do List | Build a numbered task list with `enumerate()` | none |
| 13 | PDF Merger | Combine several PDFs into one file | `pypdf` |
| 14 | Image Resizer | Shrink an image and keep its proportions | `Pillow` |
| 15 | CSV Visualizer | Chart a column from a spreadsheet | `pandas`, `matplotlib` |
| 16 | Weather Application | Get the current weather for any city | `requests` |
| 17 | Currency Converter | Convert money using live exchange rates | `requests` |
| 18 | Birthday Countdown | Count the days until your next birthday | `datetime` (built in) |
| 19 | Typing Speed Test | Measure words per minute and accuracy | `time` (built in) |
| 20 | Email Validator | Check whether an email address looks valid | `re` (built in) |
| 21 | File Organizer | Sort files into folders by extension | `pathlib`, `shutil` (built in) |
| 22 | Barcode Generator | Create a Code 128 barcode image | `python-barcode`, `Pillow` |
| 23 | Contact Book | Save contacts in a small SQLite database | `sqlite3` (built in) |
| 24 | Flashcard Quiz | Quiz yourself and get a score | none |
| 25 | Website Data Extractor | Pull the title and links from a web page | `requests`, `beautifulsoup4` |

**Tip:** "Built in" means the module comes with Python, so there's nothing to install.

---

## 🧭 Suggested Learning Path

You can start anywhere. If you'd like a guide, this order adds one new idea at a time:

1. **First steps: input, output and math**
   Calculator · Stopwatch · Birthday Countdown
2. **Making decisions and randomness**
   Dice Simulator · Number Guessing Game · Rock Paper Scissors · Password Generator · Random Color Generator
3. **Lists and loops**
   To-Do List · Expense Tracker · Flashcard Quiz · Typing Speed Test
4. **Working with text and data**
   Email Validator · Contact Book · CSV Visualizer
5. **Files, images and media**
   QR Code Generator · Barcode Generator · Image Resizer · PDF Merger · File Organizer · Text to Speech · Speech to Text
6. **Talking to the internet**
   Weather Application · Currency Converter · Website Data Extractor

---

## ▶️ How to Run a Project

### In the portal (easiest)
1. Pick a project from the list on the left.
2. Read the **Purpose & Learning** tab.
3. Open the **Python Code & Run** tab. The code is already there.
4. Check the sample inputs. Put one answer per line, in the same order as the `input()` prompts.
5. Click **▶ Run this code** and read the output in the console.
6. Change something and run it again. That's how you learn!

### In Google Colab
Some projects need things the browser runner can't do, such as uploading files, playing audio, or installing certain packages. Their project notes say so. To run them:

1. Click **▣ Copy code**.
2. Click **↗ Open in Google Colab** to open a new notebook.
3. Click in the first code cell and paste (**Ctrl/Cmd + V**).
4. Press **Shift + Enter** to run.

---

## 🧠 Know the Difference

The portal teaches three kinds of Python building blocks:

| Type | Examples |
|---|---|
| **Built-in Python** | `print()`, `input()`, `int()`, `float()`, `len()`, `range()` |
| **Python syntax** | `if`, `else`, `elif`, `for`, `while`, `break`, operators |
| **Imported libraries** | Anything brought in with `import` or `from ... import ...`, whether a standard-library module (`random`, `time`) or an extra package (`requests`, `pandas`) |

---

## 👩‍🏫 For Teachers and Parents

- Every project fits in **one short class session**.
- Use the **Teacher challenge**: students guess the output, run the code, change one value, and explain the difference.
- The commented code makes it easy to **read it out together line by line**.
- Because the portal is one file, it works in **classrooms with limited setup**. Students don't need to install anything for most projects.

---

## 🔗 Keep Learning

| Resource | What it is |
|---|---|
| 🎓 [AI University](https://srinipusuluri.github.io/AIWorld/) | AI courses, learning paths and resources in one place |
| 🐍 [PyLearn Interactive](https://srinipusuluri.github.io/Pylearn/) | Python concepts in simple, interactive lessons |
| ⌨️ [Python Playground](https://srinipusuluri.github.io/python_playground/) | Experiment with Python and practice by building |
| 📘 [Python Primer](https://srinipusuluri.github.io/python2027) | A guided reference to strengthen your basics |
| 📚 [Official Python Tutorial](https://docs.python.org/3/tutorial/index.html) | Straight from python.org |
| ▶️ [AI & Quantum Simplified on YouTube](https://www.youtube.com/@AIQuantumSimplified) | Watch, learn and build with AI Sunday |

---

## 🛠 Built With

- Plain **HTML, CSS and JavaScript** in a single file
- **[Pyodide](https://pyodide.org/)** for running Python in the browser
- **Manrope** and **DM Mono** fonts from Google Fonts

---

## 👤 About

Created by **Srini Pusuluri** for **AI Sunday**, a weekly class where students learn AI and programming by building real things.

- GitHub: [@srinipusuluri](https://github.com/srinipusuluri)
- LinkedIn: [pusulurisrinivasa](https://www.linkedin.com/in/pusulurisrinivasa)
- YouTube: [AI & Quantum Simplified](https://www.youtube.com/@AIQuantumSimplified)

⭐ If this portal helped you learn, please give the repo a star!

**Happy coding! 🐍✨**
