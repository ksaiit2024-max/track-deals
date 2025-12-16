from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory deal storage
deals = [
    {"name": "Deal A", "status": "Open"},
    {"name": "Deal B", "status": "Won"},
    {"name": "Deal C", "status": "Lost"}
]

@app.route('/')
def index():
    summary = {
        "Open": sum(1 for d in deals if d["status"] == "Open"),
        "Won": sum(1 for d in deals if d["status"] == "Won"),
        "Lost": sum(1 for d in deals if d["status"] == "Lost")
    }
    return render_template('index.html', deals=deals, summary=summary)

@app.route('/update', methods=['POST'])
def update():
    deal_index = int(request.form['index'])
    new_status = request.form['status']
    deals[deal_index]['status'] = new_status
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)