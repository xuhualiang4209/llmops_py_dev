import dotenv
from flask_migrate import Migrate
# from flask_sqlalchemy import SQLAlchemy
from injector import Injector

from config import Config
from internal.router import Router
from internal.server.http import Http
from modules import ExtensionModule
from pkg.sqlchemy import SQLAlchemy

# 导入本地环境变量
dotenv.load_dotenv()
injector = Injector([ExtensionModule])
config = Config()

app = Http(
    __name__,
    conf=config,
    db=injector.get(SQLAlchemy),
    migrate=injector.get(Migrate),
    router=injector.get(Router)
)

if __name__ == '__main__':
    app.run(debug=True)
