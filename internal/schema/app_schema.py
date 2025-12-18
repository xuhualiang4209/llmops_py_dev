from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, Length


class CompletionRequest(FlaskForm):
    """
    聊天请求
    """
    query = StringField('query', validators=[
        DataRequired(message="用户的提问是必须的"),
        Length(min=1, max=2000, message="用户的提问长度必须在1-2000之间"),
    ])
