Teximentis – Emoji & Text Sentiment Analyzer

A Flask + Socket.IO real-time sentiment detection web app

Teximentis is an interactive web application that allows users to select emojis, type sentences, and instantly receive sentiment predictions (Positive, Negative, Neutral) based on both the emoji and the text content.

It uses:

Flask as the backend

Flask-SocketIO for real-time messaging

Custom sentiment analysis logic in polarityanalyser.py

A rich UI supporting dozens of expressive emojis

🚀 Features
🧠 Intelligent Sentiment Analysis

Works using custom polarity rules inside polarityanalyser.py. Supports emoji + text together.

😀 Emoji Picker

Click any emoji to insert it into the text box.

🔥 Real-time Communication

Powered by Socket.IO, responses appear instantly in the chat area.

🪪 Login / Registration System

Users can register and log in (SQLite-based).

Project Structure:
sentiment-emojis/
│
├── app.py                     # Main Flask application
├── polarityanalyser.py        # Sentiment logic
├── templates/
│   ├── chat.html              # Main chat interface
│   ├── login.html
│   ├── register.html
│   └── other HTML templates
│
├── static/
│   ├── img/                   # All emoji images
│   ├── css/
│   └── js/
│
├── Database                   # SQLite DB file/folder
├── .venv/                     # Virtual environment (ignored by Git)
└── README.md                  # Project documentation

🛠️ Installation & Setup: 
1️⃣ Clone the repository
git clone https://github.com/<your-username>/sentiment-emojis.git
cd sentiment-emojis

2️⃣ Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
# OR
.venv\Scripts\activate      # Windows

3️⃣ Install required dependencies
pip install flask flask-socketio eventlet nltk

4️⃣ Download NLTK data (only required once)
python


Inside Python:

import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')
exit()

5️⃣ Run the app
python app.py


The server starts at:

http://127.0.0.1:4000


Open this URL in a browser.

💬 How It Works (Technical Overview)
Frontend (chat.html)

Displays emoji palette

Inserts selected emojis into a contenteditable input box

Uses Socket.IO (v4) to send messages to the backend

Displays server responses in a scrollable chat list

Backend (app.py)

Handles login/registration (SQLite)

Cleans the HTML input (removes <img> tags)

Extracts emojis via alt=""

Passes cleaned text to polarityanalyser.py

Sends back clear sentiment messages:

"The emoji and sentence together are Positive"

Sentiment Logic (polarityanalyser.py)

Evaluates:

Word polarity

Emoji sentiment weight

Combined meaning

🎨 Modern UI

Clean interface allowing seamless emoji selection, text editing, and message display.
