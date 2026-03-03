# aurarouter-macos-x64

**AuraRouter MacOS Backend**

This package is a "sidecar" for **AuraRouter**. It contains the pre-compiled binary payload required to run local LLMs on MacOS hardware (both Apple Silicon and Intel).

## What's inside?
- `llama-server`: Native MacOS binary.
- `libllama.dylib` & `libggml.dylib`: Required libraries for Metal and CPU acceleration.

## Requirements
- **OS**: MacOS 13.0 or higher.
- **Hardware**: Apple Silicon (M1/M2/M3/M4) or Intel Mac.
- **AuraRouter**: Must be installed in the same environment.

## Usage
Simply install this package into the same virtual environment as `aurarouter`:

```bash
pip install aurarouter-macos-x64
```

AuraRouter's `BinaryManager` will automatically detect this package when running on Darwin and use it for local inference.
