# N10-W02 gRPC

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/n10w02/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/n10w02/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fn10w02-181717?logo=github)](https://github.com/ohara-lab-su/n10w02/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/n10w02/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

Canon N10-W02 から gRPC で BMP 画像を取得します。

## インストール

```bash
pip install n10w02
```

[セットアップとサーバー起動](https://ohara-lab-su.github.io/n10w02/ja/tutorial.html)

## 画像取得

同じ PC でサーバーが起動している例です。別の PC の場合は `server_ip` をサーバーの IP に変更します。
約 8 MB の BMP を転送できるよう、送受信上限の既定値は双方とも 64 MiB です。
連続取得には `client.stream_bmp_bytes()` を使います。

```python
from pathlib import Path

from n10w02.grpc_server import N10W02GrpcClient
from x_logger import XLogger

logger = XLogger(log_level="info", logger_name="N10W02GrpcClient")
client = N10W02GrpcClient(server_ip="127.0.0.1", grpc_port=50051, logger=logger)
image = client.capture_bmp_bytes()
if image is not False:
    Path("capture.bmp").write_bytes(image)
    logger.info(f"Saved capture.bmp ({len(image)} bytes)")
```

## 作者

K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)

K.OHARA (ohara@mat.shimane-u.ac.jp)
