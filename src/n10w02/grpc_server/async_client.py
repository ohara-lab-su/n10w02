# K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
"""機器の公開操作を gRPC で呼び出す非同期クライアント。"""

import asyncio
from typing import Any, AsyncIterator, Optional

from grpc_frame import AsyncGrpcClient


class AsyncN10W02GrpcClient(AsyncGrpcClient):
    """公開された機器操作を名前付きの非同期メソッドとして提供する。"""

    def __init__(
        self,
        server_ip: str,
        grpc_port: int,
        logger: Optional[Any] = None,
        log_level: Optional[str] = None,
        timeout_sec: Optional[float] = None,
        max_message_mb: int = 64,
    ) -> None:
        max_message_bytes = int(max_message_mb) * 1024 * 1024
        super().__init__(
            server_ip=server_ip,
            server_port=grpc_port,
            logger=logger,
            log_level=log_level,
            timeout_sec=timeout_sec,
            grpc_options=(
                ("grpc.max_receive_message_length", max_message_bytes),
                ("grpc.max_send_message_length", max_message_bytes),
            ),
        )

    async def stream_bmp_bytes(
        self,
        fps: Optional[float] = None,
        focus: bool = False,
    ) -> AsyncIterator[bytes]:
        """BMP フレームをイベントループを止めずに受信する。"""
        frames = self.stream_call("stream_bmp_bytes", fps=fps, focus=focus)
        loop = asyncio.get_running_loop()
        close_on_exit = True
        try:
            while True:
                pending = loop.run_in_executor(None, next, frames, None)
                try:
                    frame = await asyncio.shield(pending)
                except asyncio.CancelledError:
                    # 実行中の読み取りが終わった時点で反復子を閉じる。
                    close_on_exit = False

                    def close_after_read(completed):
                        try:
                            completed.exception()
                        finally:
                            frames.close()

                    pending.add_done_callback(close_after_read)
                    raise
                if frame is None:
                    break
                yield frame
        finally:
            if close_on_exit:
                frames.close()
