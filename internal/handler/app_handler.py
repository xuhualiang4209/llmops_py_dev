import os
from dataclasses import dataclass

from flask import request
from injector import inject
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from openai import OpenAI

from internal.schema.app_schema import CompletionRequest
from internal.server import AppService
from pkg.response.response import success_message


@inject
@dataclass
class AppHandler:
    """
    应用控制器
    """
    appService: AppService

    def create_app(self):
        """创建应用"""
        app = self.appService.create_app()
        return success_message(f"应用已经成功创建，id为{app.id}")

    def query_app_by_id(self, app_id: str):
        """查询应用"""
        app = self.appService.get_app_by_id(app_id)
        return success_message(f"应用已经被查询到了，id为{app.id}，name为{app.name}")

    def update_app_by_id(self, app_id: str):
        """更新应用"""
        app = self.appService.update_app_by_id(app_id)
        return success_message(f"应用已经被更新，id为{app.id}，name为{app.name}")

    def delete_app_by_id(self, app_id: str):
        """删除应用"""
        app = self.appService.delete_app_by_id(app_id)
        return success_message(f"应用已经被删除，id为{app.id}，name为{app.name}")

    def get_app(self, app_id):
        """获取应用"""
        app = self.appService.get_app(app_id)
        return app

    def ping(self):
        return {"ping": "pong"}

    def completion(self):
        """聊天接口"""
        req = CompletionRequest()
        if not req.validate():
            return req.errors
        query = request.json.get("query")

        client = OpenAI(
            api_key=os.getenv("KIMI_API_KEY"),
            base_url=os.getenv("KIMI_API_BASE_URL"),
        )

        completion = client.chat.completions.create(
            model="kimi-k2-turbo-preview",
            messages=[
                {"role": "system",
                 "content": "你是 Kimi，由 Moonshot AI 提供的人工智能助手，你更擅长中文和英文的对话。你会为用户提供安全，有帮助，准确的回答。同时，你会拒绝一切涉及恐怖主义，种族歧视，黄色暴力等问题的回答。Moonshot AI 为专有名词，不可翻译成其他语言。"},
                {"role": "user", "content": query}
            ],
            temperature=0.6,
        )
        content = completion.choices[0].message.content
        return content

    def chat_completion(self):
        """聊天接口"""
        req = CompletionRequest()
        if not req.validate():
            return req.errors
        query = request.json.get("query")
        prompt = PromptTemplate.from_template(""" {query} """)
        llm = ChatOpenAI(
            model="kimi-k2-turbo-preview",
            api_key=os.getenv("KIMI_API_KEY"),
            base_url=os.getenv("KIMI_API_BASE_URL"),
        )
        messages = llm.invoke(prompt.invoke({"query": query}))

        output = StrOutputParser()
        content = output.invoke(messages)

        return content

    def lcel_completion(self):
        """聊天接口"""
        req = CompletionRequest()
        if not req.validate():
            return req.errors
        query = request.json.get("query")
        prompt = PromptTemplate.from_template(""" {query} """)
        llm = ChatOpenAI(
            model="kimi-k2-turbo-preview",
            api_key=os.getenv("KIMI_API_KEY"),
            base_url=os.getenv("KIMI_API_BASE_URL"),
        )
        parser = StrOutputParser()

        chain = prompt | llm | parser
        content = chain.invoke({"query": query})

        return content