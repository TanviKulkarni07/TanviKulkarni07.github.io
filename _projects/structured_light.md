---
layout: page
title: 3D reconstruction with structured light
description: Recovering 3D point clouds from projected light patterns, using classical methods and a deep network.
img: assets/img/projects/structured-light-point-cloud.jpg
importance: 2
github: https://github.com/TanviKulkarni07/EE5176_Structured_Light
---

[Code](https://github.com/TanviKulkarni07/EE5176_Structured_Light) · [Slides (PDF)](https://github.com/TanviKulkarni07/EE5176_Structured_Light/blob/master/Structured%20Light.pdf)

When a known light pattern is projected onto an uneven surface, it looks distorted to a camera viewing it from another angle. That distortion reveals how far away each point is. This project uses the effect to rebuild scenes in 3D from one camera and one projector. We simulated our own setup in Blender.

It was a term project with Amalan S and Mukhesh Pugalendhi Sudha for EE5176, Computational Photography, at IIT Madras in spring 2021.

## Many patterns: a 3D point cloud

We projected a sequence of black and white stripe patterns onto the scene. Together, the stripes give each camera pixel a code that identifies the matching projector column. Intersecting the camera and projector rays then gives the pixel's 3D position.

<div class="row">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/structured-light-scene.jpg" alt="Blender scene with a blue monkey head between two green cubes" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/structured-light-pattern.jpg" alt="The same scene with a striped light pattern projected onto it" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="row mt-md-3">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/structured-light-decoded.jpg" alt="Grayscale map of the code decoded at each pixel" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/structured-light-point-cloud.jpg" alt="Reconstructed 3D point cloud of the monkey head and cubes" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Top: the scene, and one of the projected patterns. Bottom: the decoded pixel codes, and the reconstructed point cloud.</div>

## One pattern: classical or learned?

A single random dot pattern needs only one image, but matching the dots is harder. We compared classical stereo matching with a pretrained network from [Connecting the Dots](https://github.com/autonomousvision/connecting_the_dots) (Riegler et al.). On three examples from the paper's dataset, the network gave smoother depth maps with fewer holes.

<div class="row">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/structured-light-comparison.jpg" alt="Grid comparing ground truth depth with stereo matching and the Connecting the Dots network" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Top: the inputs. Bottom: ground truth, stereo matching before and after clean-up, and the network.</div>

We also ran the network on our own Blender scene. Getting usable results took work on matching our render settings to what the network expected. Our attempts to train it on this scene, with one pattern and with three, ran into problems and remained unresolved.

<div class="row justify-content-sm-center">
  <div class="col-sm-10 mt-3 mt-md-0">
    {% include figure.liquid path="assets/img/projects/structured-light-custom-scene.jpg" alt="Inputs, ground truth and network output for the custom Blender scene" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">The network's result on our own scene.</div>

## My contribution

- Computed the depth map from the multi-pattern images.
- Explored 3D reconstruction with block matching, and stereo rectification for our own camera and projector setup.
- Built the input dataset from our Blender scene, and worked on training the network with a single pattern.
