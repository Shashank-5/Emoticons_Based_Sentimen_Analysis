from flask_socketio import SocketIO, send
from flask import Flask, redirect, render_template, request, session, url_for
import polarityanalyser as pos
import re
import sqlite3

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'

# Allow JS client to connect from same origin
socketio = SocketIO(app, cors_allowed_origins="*")


@app.route('/')
def index():
    """Load login page or main chat page."""
    if not session.get('logged_in'):
        return render_template("login.html")
    else:
        return render_template('chat.html')


@app.route('/registerpage', methods=['POST'])
def reg_page():
    return render_template("register.html")


@app.route('/register', methods=['POST'])
def reg():
    name = request.form['name']
    username = request.form['username']
    password = request.form['password']
    email = request.form['emailid']
    mobile = request.form['mobile']

    conn = sqlite3.connect("Database")
    cmd = "SELECT * FROM login WHERE username='" + username + "'"
    print(cmd)
    cursor = conn.execute(cmd)
    isRecordExist = 0
    for row in cursor:
        isRecordExist = 1

    if isRecordExist == 1:
        print("Username Already Exists")
        conn.close()
        return render_template("usernameexist.html")
    else:
        print("insert")
        cmd = (
            "INSERT INTO login VALUES('"
            + str(name) + "','"
            + str(username) + "','"
            + str(password) + "','"
            + str(email) + "','"
            + str(mobile) + "')"
        )
        print(cmd)
        print("Inserted Successfully")
        conn.execute(cmd)
        conn.commit()
        conn.close()
        return render_template("inserted.html")


@app.route('/login', methods=['POST'])
def log_in():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect("Database")
    cmd = (
        "SELECT username,password FROM login "
        "WHERE username='" + username + "' and password='" + password + "'"
    )
    print(cmd)
    cursor = conn.execute(cmd)
    isRecordExist = 0
    for row in cursor:
        isRecordExist = 1
        if isRecordExist == 1:
            session['logged_in'] = True
            session['username'] = request.form['username']
            conn.close()
            return redirect(url_for('index'))

    conn.close()
    return redirect(url_for('index'))


@app.route("/logout")
def log_out():
    # Clear the session
    session.clear()
    # Redirect the user to the main page
    return redirect(url_for('index'))


#################### SOCKET.IO ##########################

@socketio.on('connect')
def handle_connect():
    print("Client connected")
    # debug message so you know the connection works
    send("Server: connection established", broadcast=True)


@socketio.on('message')
def handleMessage(msg):
    print("Message received (raw):", msg)
    msg = msg.strip()

    if msg == "Login":
        send(msg, broadcast=True)
        return

    originalmsg = msg
    msg = msg.replace("&nbsp;", " ")

    # extract alt text from <img> tags
    msg2 = msg.split("alt=")
    x = []
    for i in msg2:
        j = i.split(">")
        k = j[0].replace("\"", " ")
        print("alt-part:", k)
        x.append(k)
    print("x list:", x)

    # find all tags
    these_regex = "<(.+?)>"
    pattern = re.compile(these_regex)
    titles = re.findall(pattern, originalmsg)
    print("titles:", titles)

    l = 0
    for m in titles:
        print("title:", m)
        # protect against index error
        if l + 1 < len(x):
            msg = msg.replace(m, x[l + 1])  # use next alt-part
        l += 1

    print("after replace msg:", msg)
    msg = msg.replace("<", "")
    msg = msg.replace(">", "")
    msg = cleanhtml(msg)
    print("After Cleaning:", msg)

    # get polarity from your analyser
    polarity = pos.polarityfind(msg)
    print("polarity =", polarity)

    if polarity == 0:
        senti = "Neutral"
    elif polarity < 0:
        senti = "Negative"
    else:
        senti = "Positive"

    print("Polarity of text:", senti)

    # ONE clear message combining emoji+sentence and result
    df = f"The emoji and sentence together are {senti}"
    print("Sending back to client:", df)

    # send this back to the browser
    send(df, broadcast=True)


@socketio.on_error()        # Handles the default namespace
def error_handler(e):
    print("Socket.IO error:", e)


def cleanhtml(raw_html):
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return cleantext


if __name__ == '__main__':
    socketio.run(app, debug=True, host='127.0.0.1', port=4000)
