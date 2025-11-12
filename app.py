from flask import Flask, redirect, render_template, url_for, request

#Initialize the Flask app
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/success')
def success():
    return 'Login Successful'

#The form with the get and post methods
@app.route('/login', methods=["GET", "POST"])
def login():
    #This is a form with post and its username is admin, then it will redirect to the success URL.
    if request.method == "POST" and request.form["username"] == "admin":
        return redirect(url_for("success"))
    
    #if method is post and username is not admin then redirect is to the index URL.
        return redirect(url_for("index"))

if __name__ == "__main":
    app.run(debug=True)
