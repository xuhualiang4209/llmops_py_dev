import uuid
from dataclasses import dataclass

# from flask_sqlalchemy import SQLAlchemy
from injector import inject

from internal.model.app import App
from pkg.sqlchemy import SQLAlchemy


@inject
@dataclass
class AppService:
    db: SQLAlchemy

    def create_app(self) -> App:
        with self.db.auto_commit():
            app = App(name="测试机器人", account_id=uuid.uuid4(), icon="", description="这是一个简单的聊天机器人")
            self.db.session.add(app)
        return app

    def get_app_by_id(self, app_id: uuid.UUID) -> App:
        return self.db.session.query(App).get(app_id)

    def update_app_by_id(self, app_id: uuid.UUID) -> App:
        with self.db.auto_commit():
            app = self.get_app_by_id(app_id)
            app.name = "华亮测试机器人"
        return app

    def delete_app_by_id(self, app_id: uuid.UUID) -> App:
        with self.db.auto_commit():
            app = self.get_app_by_id(app_id)
            self.db.session.delete(app)
        return app
