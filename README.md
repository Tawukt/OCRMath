# OCRMath

Transform a screeshot of a math formula into LaTex.

## Linux

Si erreur `ValueError: Asked to use CUDAExecutionProvider as an ONNX Runtime execution provider, but the available execution providers are ['AzureExecutionProvider', 'CPUExecutionProvider'].`.

Faire alors:
```
pip uninstall onnxruntime
pip install onnxruntime-gpu
```
