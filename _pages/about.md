---
layout: about
title: about
permalink: /
subtitle: CV & AI Research Engineer

profile:
  align: right
  image: prof_pic.jpg
  image_circular: false # crops the image to make it circular
  more_info: >
    <p>Tokyo, Japan</p>

selected_papers: false # includes a list of papers marked as "selected={true}"
social: true # includes social icons at the bottom of the page

announcements:
  enabled: false # includes a list of news items
  scrollable: true # adds a vertical scroll bar if there are more than 3 news items
  limit: 5 # leave blank to include all the news in the `_news` folder

latest_posts:
  enabled: false
  scrollable: true # adds a vertical scroll bar if there are more than 3 new posts items
  limit: 3 # leave blank to include all the blog posts
---

Hi, welcome to my website. My name is Tanvi Kulkarni. I help computers to look and learn. 
I completed an MS by research from the Indian Institute of Technology, Madras. My thesis studied deep learning-based image registration for fast segmentation in human brain scans.
My research interests are in explaining segmentation models and faster edge deployment. 

When I am not researching, I like to read, write, paint, hike and cook.

<script>
  /* The mail icon opens the visitor's email app. Many people have none set up, so also copy and show the address. */
  document.addEventListener("click", function (event) {
    var link = event.target.closest('.contact-icons a[href^="mailto:"]');
    if (!link) return;
    var address = link.getAttribute("href").replace("mailto:", "");
    var note = document.querySelector(".contact-note");
    if (!note) return;
    note.setAttribute("role", "status");
    note.textContent = address;
    if (navigator.clipboard) {
      navigator.clipboard.writeText(address).then(
        function () {
          note.textContent = "Email address copied: " + address;
        },
        function () {}
      );
    }
  });
</script>
