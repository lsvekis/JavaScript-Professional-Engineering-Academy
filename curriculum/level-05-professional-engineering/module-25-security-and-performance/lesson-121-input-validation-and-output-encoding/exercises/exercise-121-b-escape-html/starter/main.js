// escapeHtml(value) converts value to a string and replaces & < > " ' with &amp; &lt; &gt; &quot; &#39;
// renderComment({ author, text }) returns '<li><b>AUTHOR</b>: TEXT</li>' with both parts escaped.
console.log(renderComment({ author: "Eve<script>", text: 'Click <a href="x">here</a> & win' }));
