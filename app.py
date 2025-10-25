from flask import Flask, render_template, request, redirect, url_for
import datetime

app = Flask(__name__)

tickets = []
next_ticket_id = 1

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    global next_ticket_id
    ticket = {
        'id': next_ticket_id,
        'name': request.form['name'],
        'email': request.form['email'],
        'subject': request.form['subject'],
        'message': request.form['message'],
        'status': 'Open',
        'timestamp': datetime.datetime.now()
    }
    tickets.append(ticket)
    next_ticket_id += 1
    return redirect(url_for('confirmation'))

@app.route('/confirmation')
def confirmation():
    return render_template('confirmation.html')

@app.route('/tickets')
def view_tickets():
    return render_template('tickets.html', tickets=tickets)

if __name__ == '__main__':
    app.run(debug=True)
