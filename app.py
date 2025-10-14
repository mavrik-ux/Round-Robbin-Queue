from flask import Flask, request, redirect, url_for, render_template, session
from collections import deque

app = Flask(__name__)
app.secret_key = 'roundrobin_secret_key'

TIME_SLICE = 5

# ---------------- Helper Functions ---------------- #
def get_queue():
    if 'queue' not in session:
        session['queue'] = []
    return session['queue']

def set_queue(queue):
    session['queue'] = queue

def get_log():
    if 'log' not in session:
        session['log'] = []
    return session['log']

def append_log(msg):
    log = get_log()
    log.append(msg)
    session['log'] = log

def clear_all():
    session['queue'] = []
    session['log'] = []

# ---------------- Routes ---------------- #
@app.route('/')
def index():
    return render_template('home.html', queue=get_queue())

@app.route('/add', methods=['POST'])
def add_customer():
    name = request.form['name'].strip()
    tickets = int(request.form['tickets'])
    if name and tickets > 0:
        queue = get_queue()
        queue.append({'name': name, 'tickets': tickets})
        set_queue(queue)
    return redirect(url_for('index'))

@app.route('/start_serving', methods=['POST'])
def start_serving():
    queue = deque(get_queue())
    log = []
    while queue:
        customer = queue.popleft()
        name, tickets = customer['name'], customer['tickets']
        serve = min(TIME_SLICE, tickets)
        tickets -= serve
        log.append(f"✅ Serving {name} → {serve} ticket(s)")
        if tickets > 0:
            log.append(f"↩ {name} still needs {tickets} ticket(s), rejoining queue")
            queue.append({'name': name, 'tickets': tickets})
        else:
            log.append(f"🎉 {name} is fully served!")
    log.append("✔ All customers served. Desk Closed.")
    session['log'] = log
    session['queue'] = []  # Clear queue after serving
    return redirect(url_for('serve_output'))

@app.route('/serve')
def serve_output():
    return render_template('serve.html', log=get_log())

@app.route('/reset', methods=['POST'])
def reset():
    clear_all()
    return redirect(url_for('index'))

# ---------------- Run App ---------------- #
if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))  # Use environment PORT if available
    app.run(host='0.0.0.0', port=port, debug=True)