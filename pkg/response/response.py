from dataclasses import field
from typing import Any

from flask import jsonify


class Response:
    code: str
    message: str
    data: Any = field(default_factory=dict)

    def __init__(self, code: str, message: str, data: Any):
        self.code = code
        self.message = message
        self.data = data


class JsonObject:
    response: Response

    def __init__(self, resp: Response):
        self.response = resp

    def json2dict(self):
        if self.response:
            return jsonify(self.response.__dict__)
        else:
            return jsonify({})


def success_message(msg: str):
    resp = Response("200", msg, {})
    return JsonObject(resp).json2dict()
