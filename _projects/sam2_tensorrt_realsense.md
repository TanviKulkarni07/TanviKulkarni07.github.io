---
layout: page
title: Real-time SAM 2 with TensorRT
description: Segmenting and tracking objects live from an Intel RealSense camera, with SAM 2 accelerated by TensorRT.
img: assets/img/projects/sam2-realsense-thumb.jpg
importance: 1
github: https://github.com/TanviKulkarni07/sam2_trt/tree/main/trt_realsense
---

[Code](https://github.com/TanviKulkarni07/sam2_trt/tree/main/trt_realsense) · [Models on Hugging Face](https://huggingface.co/TanviKulkarni07/sam2-trt-engines)

[SAM 2](https://ai.meta.com/research/sam2/) can segment and track any object you click on in a video. This project runs it on a live Intel RealSense D435 stream and uses TensorRT to speed up inference. You click an object to select it, then the model follows it from frame to frame. Several objects can be tracked at once.

<div class="row justify-content-sm-center">
  <div class="col-sm-8 mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/sam2-realsense-demo.webp" alt="Live demo window in which SAM 2 segments and tracks objects on a small table" avoid_scaling=true class="img-fluid rounded z-depth-1" %}
  </div>
</div>
<div class="caption">Live tracking from the RealSense camera with the TensorRT engines.</div>

## How it works

1. **Export:** the SAM 2.1 Hiera-Tiny model is split into its components, such as the image encoder, mask decoder and memory encoder, and each is exported to ONNX.
2. **Optimize:** each ONNX model is compiled into its own TensorRT engine.
3. **Run live:** the engines replace the PyTorch modules in a tracking loop that takes camera frames and mouse clicks.

## Results

On a pre-recorded video, TensorRT made adding a new object **4× faster**. Tracking speed stayed about the same.

| SAM 2.1 Hiera-Tiny | Adding a new object | Tracking |
| :----------------- | :------------------ | :------- |
| PyTorch            | 6.5 FPS             | 40 FPS   |
| TensorRT           | **26 FPS**          | 39 FPS   |

On the live camera stream, TensorRT was 24% faster with one object. The gain shrank to 6% with four.

<div class="row justify-content-sm-center">
  <div class="col-sm-9 mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/sam2-fps-comparison.png" alt="Line chart of live frame rate for one to four tracked objects, with TensorRT above PyTorch throughout" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Live frame rate by number of tracked objects.</div>

Most of the speedup comes from the image encoder. The tiny model's decoder is already efficient in PyTorch, and tracking is now limited by CPU pre-processing and by USB streaming delays under WSL.

Tested on an NVIDIA GeForce RTX 4070 with Ubuntu 22.04 under WSL2. The ONNX export builds on [work by TIER IV](https://github.com/tier4/sam2_pytorch2onnx).
