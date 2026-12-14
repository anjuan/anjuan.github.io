// Blog search (see _includes/search.html). Loads /search_data.json, which
// lists every blog post, builds a lunr index in the browser and shows the
// matching posts with their date and a short excerpt.
(function () {
  var form = document.getElementById('site_search');
  var box = document.getElementById('search_box');
  var status = document.getElementById('search_status');
  var list = document.getElementById('search_results');
  if (!form || !box || !list || typeof lunr === 'undefined') return;

  var posts = null;
  var index = null;

  var ready = fetch('/search_data.json')
    .then(function (response) { return response.json(); })
    .then(function (data) {
      posts = data;
      index = lunr(function () {
        this.ref('id');
        this.field('title', { boost: 10 });
        this.field('categories', { boost: 5 });
        this.field('excerpt', { boost: 3 });
        this.field('content');
      });
      Object.keys(data).forEach(function (id) {
        var post = data[id];
        index.add({
          id: id,
          title: post.title,
          categories: post.categories,
          excerpt: post.excerpt,
          content: post.content
        });
      });
    });

  function element(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function show(query) {
    list.textContent = '';
    if (!query) {
      status.textContent = '';
      return;
    }
    var results = index.search(query);
    if (!results.length) {
      status.textContent = 'No posts match "' + query + '". Try a different word, or browse the categories.';
      return;
    }
    status.textContent = results.length + (results.length === 1 ? ' post matches' : ' posts match') + ' "' + query + '".';
    results.forEach(function (result) {
      var post = posts[result.ref];
      var item = element('li', 'site-search-result');
      var link = element('a', null, post.title);
      link.href = post.url;
      item.appendChild(link);
      item.appendChild(element('span', 'site-search-date', post.date));
      if (post.excerpt) item.appendChild(element('p', 'site-search-excerpt', post.excerpt));
      list.appendChild(item);
    });
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var query = box.value.trim();
    ready.then(function () { show(query); });
    if (window.history && history.replaceState) {
      var url = new URL(window.location.href);
      if (query) { url.searchParams.set('q', query); } else { url.searchParams.delete('q'); }
      history.replaceState(null, '', url);
    }
  });

  // A search address like /blog/?q=burnout runs the search on arrival.
  var initial = new URLSearchParams(window.location.search).get('q');
  if (initial) {
    box.value = initial;
    ready.then(function () { show(initial.trim()); });
  }
})();
