---
layout: archive
title: "Publications"
permalink: /publications/
author_profile: true
---

{% if site.author.googlescholar %}
  <div class="wordwrap">You can also find my articles on <a href="{{site.author.googlescholar}}">my Google Scholar profile</a>.</div>
{% endif %}

{% include base_path %}

<div class="pub-filter" role="group" aria-label="Filter publications">
  <button type="button" class="pub-filter__btn is-active" data-filter="all">All</button>
  <button type="button" class="pub-filter__btn" data-filter="first">First author</button>
</div>

{% assign pubs_by_year = site.data.publications | group_by: "year" | sort: "name" | reverse %}
{% for group in pubs_by_year %}
<h2 class="pub-year" data-year="{{ group.name }}">{{ group.name }}</h2>
<div class="pub-list">
{% for pub in group.items %}
  {% assign thumb_path = "/images/pubs/" | append: pub.thumb %}
  {% assign has_thumb = site.static_files | where: "path", thumb_path | size %}
  {% assign main_link = pub.links | first %}
  <article class="pub-item{% if pub.first_author %} is-first{% endif %}" id="{{ pub.key }}">
    <a class="pub-thumb" href="{{ main_link.url }}" aria-label="{{ pub.title | escape }}">
      {% if has_thumb > 0 %}
        <img src="{{ base_path }}{{ thumb_path }}" alt="Highlight figure from {{ pub.title | escape }}" loading="lazy">
      {% else %}
        <span class="pub-thumb__placeholder">{{ pub.venue }}</span>
      {% endif %}
    </a>
    <div class="pub-body">
      <div class="pub-badges">
        <span class="pub-venue">{{ pub.venue }}</span>
        {% if pub.first_author %}<span class="pub-first">First author</span>{% endif %}
      </div>
      <div class="pub-title"><a href="{{ main_link.url }}">{{ pub.title }}</a></div>
      <div class="pub-authors">{{ pub.authors | replace: "Winson Chen", "<strong class='pub-me'>Winson Chen</strong>" }}</div>
      {% if pub.tldr %}<p class="pub-tldr">{{ pub.tldr }}</p>{% endif %}
      <div class="pub-links">
        {% for l in pub.links %}<a class="pub-btn" href="{{ l.url }}">{{ l.name }}</a>{% endfor %}
      </div>
    </div>
  </article>
{% endfor %}
</div>
{% endfor %}

<script>
  (function () {
    var buttons = document.querySelectorAll('.pub-filter__btn');
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var onlyFirst = btn.getAttribute('data-filter') === 'first';
        buttons.forEach(function (b) { b.classList.toggle('is-active', b === btn); });
        document.querySelectorAll('.pub-item').forEach(function (item) {
          item.style.display = (!onlyFirst || item.classList.contains('is-first')) ? '' : 'none';
        });
        document.querySelectorAll('.pub-list').forEach(function (list) {
          var visible = Array.prototype.some.call(list.querySelectorAll('.pub-item'), function (i) { return i.style.display !== 'none'; });
          list.style.display = visible ? '' : 'none';
          list.previousElementSibling.style.display = visible ? '' : 'none';
        });
      });
    });
  })();
</script>

# Talks
**Early Experience with Transformer-Based Similarity Analysis for DataRaceBench** \\
In-person talk at Correctness workshop at SC'22
11/18/2022 \\
*Dallas, Texas*



<!-- New style rendering if publication categories are defined -->
<!-- {% if site.publication_category %}
  {% for category in site.publication_category  %}
    {% assign title_shown = false %}
    {% for post in site.publications reversed %}
      {% if post.category != category[0] %}
        {% continue %}
      {% endif %}
      {% unless title_shown %}
        <h2>{{ category[1].title }}</h2><hr />
        {% assign title_shown = true %}
      {% endunless %}
      {% include archive-single.html %}
    {% endfor %}
  {% endfor %}
{% else %}
  {% for post in site.publications reversed %}
    {% include archive-single.html %}
  {% endfor %}
{% endif %} -->



