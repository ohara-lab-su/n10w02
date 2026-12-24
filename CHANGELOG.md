# Changelog

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/n10w02/blob/main/CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/n10w02/blob/main/CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fn10w02-181717?logo=github)](https://github.com/ohara-lab-su/n10w02/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/n10w02/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

## v0.0.11 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.0.10 (2026-12-22)

- Use the Python selected by `python` when running Python files directly.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.0.9 (2026-12-22)

- Exposed the installed distribution version through the package
  `__version__` and `version.py`'s `version()`. Manage the version in
  pyproject.toml.
  DeviceProxy Factory is installed as a declared dependency.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

- Registered synchronous and asynchronous gRPC clients for
  `N10W02Ctrl`. Select the device by name via the shared DeviceProxy
  and update its type hints with `install-pyi.py`.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.0.8, 2026-12-18

- On Python 3.7 through 3.13, annotations on `N10W02Ctrl` are evaluated when
  methods are defined. Code reading `__annotations__` directly should accept
  type objects. Capture calls and the Python minimum (3.7) are unchanged.
- Added project links to package metadata and updated the capture examples
  and changelog links in both languages.

## v0.0.7

- Published the README, changelog and Pages tutorial in English and Japanese.

## v0.0.6

- Added an English README and language links.

## v0.0.5

- Automated PyPI publishing and updated dependency names to `xlogger-py` and
  `ese774-frame`.
- Switched the single-frame and streaming examples from cobotta4/server5 to
  cobotta3/server4.

## v0.0.4, 2026-08-10, nakada

- Extended gRPC image transfer functionality
  - Added continuous image transfer using server-streaming, in line with `grpc_frame` support for `StreamCall` (v0.5.11).
  - Preserved the existing single-image acquisition method, `capture_bmp_bytes()`.
  - Added `stream_bmp_bytes()` to allow continuous image acquisition over a single gRPC connection.
  - Separated ordinary API calls from image streaming:
    - Ordinary API: unary RPC via `Call`.
    - Continuous image transfer: server-streaming RPC via `StreamCall`.
  - Added support for `fps` to specify the image acquisition interval.
  - When `focus=True`, focusing is performed only when the stream starts.
  - COM access continues to go through `ComExecutionRunner` / `ThreadSafeCtrlProxy`, preserving the existing COM execution model.
  - The image server is responsible only for image acquisition and transfer; image processing, object recognition, coordinate extraction, and related tasks can be implemented freely on the client side.

- Updated examples
  - Updated `n10w02_server.py` to use a server configuration that supports streaming.
  - Retained the existing single-image client, `n10w02_client.py`.
  - Added `n10w02_client_stream.py`, which uses server-streaming.
  - Corrected import paths to match the current `n10w02.grpc_server` package structure.

- Backward compatibility
  - The existing `capture_bmp_bytes()` method and conventional gRPC client API are unchanged.
  - Streaming is an additional feature; the existing single-call API remains available.

## v0.0.3, 2026-07-28, nakada

- After cobotta3/4 setup.

## v0.0.2, 2026-07-15, nakada

- Improvements
  - Added `x_logger` support to `N10W02Ctrl`.
  - Enhanced logging for control operations.
  - Improved exception handling for server operation:
    - Only connection failures during startup raise exceptions.
    - After startup, control operations handle exceptions internally, log them, and return `False`.

## v0.0.1, 2026-07-15, nakada

- Fixes.

## v0.0.0, 2026-07-03, nakada

- Initial release
  - grpc_server
  - local_ctrl
