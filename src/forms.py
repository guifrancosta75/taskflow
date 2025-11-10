from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired


class TaskForm(FlaskForm):
    title = StringField('Título', validators=[DataRequired()])
    description = TextAreaField('Descrição')
    status = SelectField('Status', choices=[
                         ('todo', 'A Fazer'), ('doing', 'Em Progresso'), ('done', 'Concluído')])
    priority = SelectField('Prioridade', choices=[(
        'low', 'Baixa'), ('medium', 'Média'), ('high', 'Alta')])
    submit = SubmitField('Salvar')
