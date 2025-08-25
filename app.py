from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

@app.route('/services')
def services():
    return render_template("services.html")

@app.route('/bot')
def bot():
    return render_template("bot.html")

@app.route('/help')
def help():
    return render_template("help.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/register')
def register():
    return render_template("register.html")

if __name__ == '__main__':
    app.run(debug=True)
