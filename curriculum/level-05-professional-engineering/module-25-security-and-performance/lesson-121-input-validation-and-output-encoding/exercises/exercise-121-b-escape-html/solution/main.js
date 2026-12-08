const MAP = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (c) => MAP[c]);
const renderComment = ({ author, text }) => `<li><b>${escapeHtml(author)}</b>: ${escapeHtml(text)}</li>`;
console.log(renderComment({ author: "Eve<script>", text: 'Click <a href="x">here</a> & win' }));
