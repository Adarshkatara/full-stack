from flask import Flask, render_template
from list_students import get_students
app = Flask(__name__)


@app.route("/user")
def get_user():
    return "muskuraiye aap gla mein hai"

#***************************************************************************************************************************************************

@app.route("/flask")
def flask_fun():
    return "welcome back"

@app.route("/sec")
def sec_detail():
    return "section - F"


#***************************************************************************************************************************************************

@app.route("/html")

def test_html():
    list_name=get_students()
    return render_template("htmlwork.html", x=list_name)#ye template mein jaake search karega htmlwork.html ko toh usse liye humne same folder mein jaake templates naam ka folder banana padega


#***************************************************************************************************************************************************

if __name__ == "__main__":                                      
    app.run(debug=True)
    