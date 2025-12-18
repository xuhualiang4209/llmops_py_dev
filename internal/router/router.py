from dataclasses import dataclass

from flask import Flask, Blueprint
from injector import inject

from internal.handler import AppHandler


@inject
@dataclass
class Router:
    """
    路由类
    """
    handler: AppHandler

    def register_route(self, app: Flask):
        """
        注册路由
        :param app:
        :return:
        """
        bp = Blueprint('llmops', __name__, url_prefix='')
        bp.add_url_rule('/ping', methods=['GET', 'POST', 'DELETE'], view_func=self.handler.ping)
        bp.add_url_rule("/chat/completion", methods=['GET', 'POST'], view_func=self.handler.completion)
        bp.add_url_rule("/chat_completion", methods=['GET', 'POST'], view_func=self.handler.chat_completion)
        bp.add_url_rule("/lcel_completion", methods=['GET', 'POST'], view_func=self.handler.lcel_completion)
        bp.add_url_rule("/app_add", methods=['GET', 'POST'], view_func=self.handler.create_app)
        bp.add_url_rule("/app_query/<app_id>", methods=['GET', 'POST'], view_func=self.handler.query_app_by_id)
        bp.add_url_rule("/app_update/<app_id>", methods=['GET', 'POST'], view_func=self.handler.update_app_by_id)
        bp.add_url_rule("/app_delete/<app_id>", methods=['GET', 'POST'], view_func=self.handler.delete_app_by_id)
        app.register_blueprint(bp)
