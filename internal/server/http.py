import os

from flask import Flask
from flask_migrate import Migrate

from config import Config
from internal.exception import CustomException
from internal.router import Router
from pkg.response import Response, HttpCode, JsonObject
from pkg.sqlchemy import SQLAlchemy


# from flask_sqlalchemy import SQLAlchemy


class Http(Flask):
    """
    http服务
    """

    def __init__(self, *args, conf: Config, db: SQLAlchemy, migrate: Migrate, router: Router, **kwargs):
        # 调用父类构造函数初始化
        super().__init__(*args, **kwargs)
        # 初始化应用配置
        self.config.from_object(conf)
        # 注册绑定异常错误处理
        self.register_error_handler(Exception, self._handle_error_exception)
        # 初始化flask数据库
        db.init_app(self)

        migrate.init_app(self, db, directory='internal/migration')
        with self.app_context():
            # _ = App()
            db.create_all()
        # 注册应用路由
        router.register_route(self)

    def _handle_error_exception(self, error: Exception):
        """
        异常处理
        """
        # 异常是不是我们自定义的异常，如果是可以提取出code和message等信息
        if isinstance(error, CustomException):
            return JsonObject(Response(
                code=error.code,
                message=error.message,
                data=error.data if error.data else {}
            )).json2dict()
            # 如果不是我们自定义的异常，则有可能是程序或数据库抛出的异常，也可以提取信息，设置为fail状态码
        if not self.debug or os.getenv("FLASK_ENV") == "development":
            raise error  # 抛出异常，让flask处理，并返回500错误码
        else:
            return JsonObject(Response(
                code=HttpCode.FAIL,
                message=str(error),
                data={}
            )).json2dict()
