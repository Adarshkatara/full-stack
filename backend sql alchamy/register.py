from flask import Flask, render_template
from form import RegisterForm
from templates.model.user import User, db

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
db.init_app(app)


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        username = form.username.data
        mobile = form.mobile_number.data
        email = form.email.data
        password=form.password.data
        user = User(username=username, mobile=mobile, email=email,password=form.password.data)
        db.session.add(user)
        db.session.commit()
        # pass a form or None to the login template so templates that expect `form` won't error
        return render_template("login.html", message="registration is successful", form=form)

    return render_template('register.html', form=form)


if __name__ == '__main__':
    app.run(debug=True)