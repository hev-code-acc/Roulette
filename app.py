from flask import Flask, render_template, request, redirect, url_for, session, flash
from data import User, Session


app = Flask(__name__)
app.secret_key = 'your-secret-key-here'


@app.route('/', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        login = request.form['login']
        password = request.form['password']

        with Session() as db_session:
            user = db_session.query(User).filter_by(login=login, password=password).first()

        if user:
            session['user_id'] = user.id
            flash('Вы успешно вошли!', 'success')
            return redirect(url_for('profile'))
        else:
            flash('Неверный логин или пароль', 'error')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        login = request.form['login']
        password = request.form['password']

        with Session() as db_session:
            existing_user = db_session.query(User).filter_by(login=login).first()
            if existing_user:
                flash('Пользователь с таким логином уже существует', 'error')
            else:
                new_user = User(login=login, password=password)
                db_session.add(new_user)
                db_session.commit()
                flash('Регистрация прошла успешно! Теперь войдите.', 'success')
                return redirect(url_for('auth'))

    return render_template('register.html')

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        flash('Пожалуйста, войдите', 'error')
        return redirect(url_for('auth'))
    return "Добро пожаловать! Это ваш профиль."



if __name__ == '__main__':
    app.run(debug=True)