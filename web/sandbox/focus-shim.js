/* Focus shim for the sandboxed preview. The preview is a cross-origin iframe, and browsers ignore
   element.focus() there until the visitor has clicked inside the frame. Without this shim, code that moves
   focus to the first invalid field would see document.activeElement stay on <body>. When the real focus()
   call is ignored, the shim remembers the element, reports it as document.activeElement and fires the
   focus and focusin events, so lessons about focus management behave as they would on a real page.
   Real focus (after a click inside the preview) always wins. */
(function () {
  "use strict";
  const proto = HTMLElement.prototype;
  const realFocus = proto.focus, realBlur = proto.blur;
  const desc = Object.getOwnPropertyDescriptor(Document.prototype, "activeElement");
  let virtual = null;
  const real = (doc) => desc.get.call(doc);
  proto.focus = function (options) {
    realFocus.call(this, options);
    if (real(document) === this) { virtual = null; return; }
    const focusable = this.isConnected && !this.disabled && (this.tabIndex >= 0 || this.hasAttribute("tabindex") || /^(INPUT|SELECT|TEXTAREA|BUTTON|A)$/.test(this.tagName));
    if (!focusable || virtual === this) return;
    const prev = virtual;
    virtual = this;
    if (prev) { prev.dispatchEvent(new FocusEvent("blur", { relatedTarget: this })); prev.dispatchEvent(new FocusEvent("focusout", { bubbles: true, relatedTarget: this })); }
    this.dispatchEvent(new FocusEvent("focus", { relatedTarget: prev }));
    this.dispatchEvent(new FocusEvent("focusin", { bubbles: true, relatedTarget: prev }));
  };
  proto.blur = function () {
    if (virtual === this) {
      virtual = null;
      this.dispatchEvent(new FocusEvent("blur"));
      this.dispatchEvent(new FocusEvent("focusout", { bubbles: true }));
    }
    realBlur.call(this);
  };
  Object.defineProperty(Document.prototype, "activeElement", {
    configurable: true,
    get() {
      const r = real(this);
      if (this === document && virtual && virtual.isConnected && (r === null || r === this.body)) return virtual;
      return r;
    },
  });
  document.addEventListener("focusin", (e) => { if (e.isTrusted) virtual = null; }, true);
})();
