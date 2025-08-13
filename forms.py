from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class CourseEnrollmentForm(FlaskForm):
    name = StringField('Student Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    course = SelectField('Course', choices=[
        ('python', 'Python Programming'),
        ('web', 'Web Development'),
        ('data', 'Data Science'),
        ('ai', 'Artificial Intelligence')
    ], validators=[DataRequired()])
    age = IntegerField('Age', validators=[DataRequired(), NumberRange(min=18, max=60, message="Age must be between 18 and 60")])
    submit = SubmitField('Enroll')
