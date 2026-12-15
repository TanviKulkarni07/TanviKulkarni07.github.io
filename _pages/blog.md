---
layout: page
permalink: /blog/
title: blog
description: Life happens between working hard and idling around, and I want to chatter about it.
nav: true
nav_order: 6
---

<!-- Articles come from _data/substack.json, refreshed by bin/update_substack.py. -->
<style>
  .blog-cover {
    aspect-ratio: 3 / 2;
    object-fit: cover;
    width: 100%;
  }
</style>

{% for post in site.data.substack.posts %}

<div class="row mb-5" data-feed="{{ site.data.substack.source }}">
  {% if post.cover %}
  <div class="col-sm-4 mb-3">
    <a href="{{ post.url | escape }}" target="_blank" aria-hidden="true" tabindex="-1">
      <img class="blog-cover rounded z-depth-1" src="{{ post.cover | escape }}" alt="" loading="lazy">
    </a>
  </div>
  {% endif %}
  <div class="col-sm">
    <h3><a href="{{ post.url | escape }}" target="_blank">{{ post.title | escape }}</a></h3>
    <p>{{ post.description | escape }}</p>
    <p class="post-meta">{{ post.date | date: '%B %-d, %Y' }} &nbsp;&middot;&nbsp; {{ post.minutes }} min read &nbsp;&middot;&nbsp; Substack</p>
  </div>
</div>
{% endfor %}

[Read and subscribe on Substack](https://tanvi996461.substack.com)
