---
layout: page
permalink: /blog/
title: blog
description: Life happens between working hard and idling around, and I want to chatter about it.
nav: true
nav_order: 6
---

<!-- Articles come from the Substack feed set under `external_sources` in _config.yml. -->
<style>
  .blog-cover {
    aspect-ratio: 3 / 2;
    object-fit: cover;
    width: 100%;
  }
</style>

{% for post in site.posts %}
{% assign cover = post.feed_content | split: '<img src="' | slice: 1 | first | split: '"' | first | replace: 'w_1456', 'w_600' %}
{% assign read_time = post.feed_content | strip_html | number_of_words | divided_by: 200 | plus: 1 %}

<div class="row mb-5">
  {% if cover %}
  <div class="col-sm-4 mb-3">
    <a href="{{ post.redirect }}" target="_blank" aria-hidden="true" tabindex="-1">
      <img class="blog-cover rounded z-depth-1" src="{{ cover }}" alt="" loading="lazy">
    </a>
  </div>
  {% endif %}
  <div class="col-sm">
    <h3><a href="{{ post.redirect }}" target="_blank">{{ post.title }}</a></h3>
    <p>{{ post.description }}</p>
    <p class="post-meta">{{ post.date | date: '%B %-d, %Y' }} &nbsp;&middot;&nbsp; {{ read_time }} min read &nbsp;&middot;&nbsp; {{ post.external_source }}</p>
  </div>
</div>
{% endfor %}

[Read and subscribe on Substack](https://tanvi996461.substack.com)
