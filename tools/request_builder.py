# @File: request_builder.py
# -*- coding: utf-8 -*-
# __author:"super"
# @time:2025/7/25 14:14
# --coding:utf-8--
from abc import ABC, abstractmethod

from get_define.base_model import JSONRequest, FormURLEncodedRequest, MultipartFormDataRequest, BaseHTTPRequest, \
    PreparedRequest, TextPlainRequest

"""
请求构建器模块，负责根据不同内容类型构建相应的 HTTP 请求对象。
"""


class RequestBuilder(ABC):
    @abstractmethod
    def build_request(self, prepared_request: PreparedRequest) -> BaseHTTPRequest:
        pass


class JSONRequestBuilder(RequestBuilder):
    def build_request(self, prepared_request: PreparedRequest) -> JSONRequest:
        return JSONRequest(
            url=prepared_request.url,
            method=prepared_request.method,
            headers=prepared_request.headers,
            params=prepared_request.params,
            json=prepared_request.request_body
        )


class FormURLEncodedRequestBuilder(RequestBuilder):
    def build_request(self, prepared_request: PreparedRequest) -> FormURLEncodedRequest:
        return FormURLEncodedRequest(url=prepared_request.url,
                                     method=prepared_request.method,
                                     headers=prepared_request.headers,
                                     params=prepared_request.params,
                                     data=prepared_request.request_body
                                     )


class MultipartFormDataRequestBuilder(RequestBuilder):
    def build_request(self, prepared_request: PreparedRequest) -> MultipartFormDataRequest:
        return MultipartFormDataRequest(
            url=prepared_request.url,
            method=prepared_request.method,
            headers=prepared_request.headers,
            params=prepared_request.params,
            data=prepared_request.request_body,
            files=prepared_request.files
        )


class TextPlainRequestBuilder(RequestBuilder):
    def build_request(self, prepared_request: PreparedRequest) -> TextPlainRequest:
        return TextPlainRequest(
            url=prepared_request.url,
            method=prepared_request.method,
            headers=prepared_request.headers,
            params=prepared_request.params,
            data=prepared_request.request_body
        )
