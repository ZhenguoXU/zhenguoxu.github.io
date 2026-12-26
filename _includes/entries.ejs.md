```{=html}
<% for (const item of items) {
   const tags = [].concat(item.categories || []);
   const stamp = item.date instanceof Date ? item.date.toISOString().slice(0, 10) : (item.date || "");
%>
<article class="zx-entry">
  <div class="zx-entry-meta">
    <% if (stamp) { %><time><%- stamp %></time><% } %>
    <% for (const tag of tags) { %><span class="zx-tag"><%- tag %></span><% } %>
  </div>
  <h2><a href="<%- item.path %>"><%- item.title %></a></h2>
  <% if (item.description) { %><p><%- item.description %></p><% } %>
</article>
<% } %>
```
