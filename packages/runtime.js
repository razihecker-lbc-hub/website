/* Tiny renderer for League Bound package pages (exported from Claude Design notebook boards). */
(function () {
  var defs = {};
  class DCLogic {
    constructor(props) { this.props = props || {}; this.state = {}; }
    setState(p) { Object.assign(this.state, p); if (this.__root) this.__root.schedule(); }
  }
  var ONE = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/, ANY = /\{\{\s*([^}]+?)\s*\}\}/g;
  function lookup(scope, path) {
    var parts = path.trim().split('.'), v = scope[parts[0]];
    for (var i = 1; i < parts.length; i++) { if (v == null) return undefined; v = v[parts[i]]; }
    return v;
  }
  function interp(str, scope) {
    var m = str.match(ONE);
    if (m) return lookup(scope, m[1]);
    return str.replace(ANY, function (_, p) { var v = lookup(scope, p); return v == null ? '' : String(v); });
  }
  function has(s) { return s.indexOf('{{') >= 0; }
  function camel(n) { return n.replace(/-([a-z])/g, function (_, c) { return c.toUpperCase(); }); }

  class Root {
    constructor(container, name, props) { this.container = container; this.kids = {}; this.inst = this.create(name, props); this.render(); }
    create(name, props) {
      var d = defs[name], inst = new d.Cls(Object.assign({}, d.defaults, props || {}));
      inst.__root = this; inst.__def = d; return inst;
    }
    schedule() { var self = this; if (this.pending) return; this.pending = true; setTimeout(function () { self.pending = false; self.render(); }, 0); }
    render() {
      var ae = document.activeElement, path = null, sel = null;
      if (ae && ae !== this.container && this.container.contains(ae)) {
        path = []; var n = ae;
        while (n !== this.container) { path.unshift(Array.prototype.indexOf.call(n.parentNode.childNodes, n)); n = n.parentNode; }
        try { sel = [ae.selectionStart, ae.selectionEnd]; } catch (e) {}
      }
      var nodes = this.renderInst(this.inst, 'r');
      this.container.replaceChildren.apply(this.container, nodes);
      if (path) {
        var t = this.container;
        for (var i = 0; i < path.length && t; i++) t = t.childNodes[path[i]];
        if (t && t.focus) { t.focus({ preventScroll: true }); if (sel && sel[0] != null && t.setSelectionRange) { try { t.setSelectionRange(sel[0], sel[1]); } catch (e) {} } }
      }
    }
    renderInst(inst, key) {
      var vals = inst.renderVals(), out = [], self = this;
      inst.__def.tpl.childNodes.forEach(function (c) { self.build(c, vals, out, key); });
      return out;
    }
    build(node, scope, out, key) {
      var self = this;
      if (node.nodeType === 3) { out.push(document.createTextNode(has(node.data) ? interp(node.data, scope) : node.data)); return; }
      if (node.nodeType !== 1) return;
      var tag = node.tagName.toLowerCase();
      if (tag === 'template' && node.dataset.sc) {
        if (node.dataset.sc === 'if') {
          if (interp(node.getAttribute('value'), scope)) node.content.childNodes.forEach(function (c) { self.build(c, scope, out, key); });
          return;
        }
        var list = interp(node.getAttribute('list'), scope) || [], as = node.getAttribute('as');
        list.forEach(function (item) { var s = Object.assign({}, scope); s[as] = item; node.content.childNodes.forEach(function (c) { self.build(c, s, out, key); }); });
        return;
      }
      if (tag === 'dc-import') {
        var name = node.getAttribute('name'), k = key + '/' + name, props = {};
        Array.prototype.forEach.call(node.attributes, function (a) {
          if (a.name === 'name' || a.name.indexOf('hint-') === 0) return;
          props[camel(a.name)] = has(a.value) ? interp(a.value, scope) : a.value;
        });
        var child = this.kids[k];
        if (!child) child = this.kids[k] = this.create(name, props);
        else child.props = Object.assign({}, defs[name].defaults, props);
        Array.prototype.push.apply(out, this.renderInst(child, k));
        return;
      }
      var el = node.cloneNode(false);
      Array.prototype.slice.call(el.attributes).forEach(function (a) {
        if (a.name.indexOf('hint-') === 0) { el.removeAttribute(a.name); return; }
        if (!has(a.value)) return;
        var v = interp(a.value, scope);
        if (a.name.indexOf('on') === 0) {
          el.removeAttribute(a.name);
          var ev = a.name.slice(2); if (ev === 'change') ev = 'input';
          if (typeof v === 'function') el.addEventListener(ev, v);
          return;
        }
        if (a.name === 'value') { el.removeAttribute('value'); el.value = v == null ? '' : v; return; }
        if (a.name === 'disabled') { if (v) el.setAttribute('disabled', ''); else el.removeAttribute('disabled'); return; }
        el.setAttribute(a.name, v == null ? '' : String(v));
      });
      if (tag !== 'textarea') node.childNodes.forEach(function (c) { var tmp = []; self.build(c, scope, tmp, key); tmp.forEach(function (n) { el.appendChild(n); }); });
      out.push(el);
    }
  }
  window.DC = {
    define: function (name, defaults, factory, tplId) { defs[name] = { Cls: factory(DCLogic), defaults: defaults, tpl: document.getElementById(tplId).content }; },
    mount: function (container, name, props) { return new Root(container, name, props); }
  };
})();
