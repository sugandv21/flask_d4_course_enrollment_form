from flask import Flask, render_template, flash, redirect, url_for
from forms import CourseEnrollmentForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

@app.route('/')
def home():
    return render_template('layout/home.html')

@app.route('/enroll', methods=['GET', 'POST'])
def enroll():
    form = CourseEnrollmentForm()
    if form.validate_on_submit():
        name = form.name.data
        course = dict(form.course.choices).get(form.course.data)
        flash(f"Hi {name}, you enrolled in {course}!", "success")
        return redirect(url_for('home'))
    return render_template('layout/enroll.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)

