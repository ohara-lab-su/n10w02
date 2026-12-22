# -*- coding: utf-8 -*-
"""N10-W02 gRPC client/server helpers."""

# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
from grpc_frame import DeviceProxy, register_device_proxy

from .async_client import AsyncN10W02GrpcClient
from .n10w02_grpc_client import N10W02GrpcClient
from .n10w02_grpc_server import n10w02_grpc_server


DEVICE_PROXY_NAME = 'N10W02Ctrl'
DEVICE_PROXY_ALIASES = ['n10w02', 'N10W02']

register_device_proxy(
    DEVICE_PROXY_NAME,
    async_client_cls=AsyncN10W02GrpcClient,
    sync_client_cls=N10W02GrpcClient,
    default_async_mode=False,
    aliases=DEVICE_PROXY_ALIASES,
)


__all__ = [
    "DeviceProxy",
    "AsyncN10W02GrpcClient",
    "N10W02GrpcClient",
    "n10w02_grpc_server",
]
