/* Raycast macOS 2.15.1.0 Simplified Chinese Runtime Localization Engine */
(function () {
  "use strict";

  if (window.__RAYCAST_ZH_CN_LOADED__) return;
  window.__RAYCAST_ZH_CN_LOADED__ = true;

  var rawDict = window.__RAYCAST_ZH_CN_DICT__ || {};
  var exactMap = new Map();
  var normMap = new Map();

  function normalizeKey(str) {
    return str
      .replace(/[\u2018\u2019]/g, "'")
      .replace(/[\u201C\u201D]/g, '"')
      .replace(/\.\.\./g, "\u2026")
      .replace(/\s+/g, " ")
      .trim();
  }

  for (var k in rawDict) {
    if (!Object.prototype.hasOwnProperty.call(rawDict, k)) continue;
    var v = rawDict[k];
    if (typeof v !== "string" || !v || v === k) continue;
    exactMap.set(k, v);
    var nk = normalizeKey(k);
    if (!normMap.has(nk)) {
      normMap.set(nk, v);
    }
  }

  // Dynamic interpolated string rules (ordered from specific to general)
  var PATTERNS = [
    // Counts & pagination
    [/^Results\s*\((\d+)\)$/, function (_, n) { return "结果 (" + n + ")"; }],
    [/^(\d+)\s+results?$/i, function (_, n) { return n + " 条结果"; }],
    [/^(\d+)\s+items?$/i, function (_, n) { return n + " 项"; }],
    [/^(\d+)\s+commands?$/i, function (_, n) { return n + " 个命令"; }],
    [/^(\d+)\s+extensions?$/i, function (_, n) { return n + " 个扩展"; }],
    [/^(\d+)\s+notes?$/i, function (_, n) { return n + " 条笔记"; }],
    [/^(\d+)\s+snippets?$/i, function (_, n) { return n + " 个文本片段"; }],
    [/^(\d+)\s+quicklinks?$/i, function (_, n) { return n + " 个快速链接"; }],
    [/^(\d+)\s+chats?$/i, function (_, n) { return n + " 个对话"; }],
    [/^(\d+)\s+files?$/i, function (_, n) { return n + " 个文件"; }],
    [/^(\d+)\s+folders?$/i, function (_, n) { return n + " 个文件夹"; }],
    [/^(\d+)\s+apps?$/i, function (_, n) { return n + " 个应用"; }],
    [/^(\d+)\s+applications?$/i, function (_, n) { return n + " 个应用程序"; }],
    [/^(\d+)\s+windows?$/i, function (_, n) { return n + " 个窗口"; }],
    [/^(\d+)\s+characters?$/i, function (_, n) { return n + " 个字符"; }],
    [/^(\d+)\s+words?$/i, function (_, n) { return n + " 个词"; }],
    [/^(\d+)\s+lines?$/i, function (_, n) { return n + " 行"; }],
    [/^(\d+)\s+messages?$/i, function (_, n) { return n + " 条消息"; }],
    [/^(\d+)\s+members?$/i, function (_, n) { return n + " 位成员"; }],
    [/^(\d+)\s+selected$/i, function (_, n) { return "已选 " + n + " 项"; }],
    [/^(\d+)\s+of\s+(\d+)$/i, function (_, a, b) { return a + " / " + b; }],
    [/^(\d+)\s+more$/i, function (_, n) { return "还有 " + n + " 项"; }],
    [/^(\d+)\s+updates?\s+available$/i, function (_, n) { return n + " 个可用更新"; }],
    [/^(\d+)\s+threads?$/i, function (_, n) { return n + " 个线程"; }],
    [/^(\d+)\s+attachments?$/i, function (_, n) { return n + " 个附件"; }],
    [/^(\d+)\s+screenshots?$/i, function (_, n) { return n + " 张截屏"; }],
    [/^(\d+)\s+events?$/i, function (_, n) { return n + " 个日程"; }],
    [/^(\d+)\s+contacts?$/i, function (_, n) { return n + " 位联系人"; }],
    [/^(\d+)\s+presets?$/i, function (_, n) { return n + " 个预设"; }],
    [/^(\d+)\s+models?$/i, function (_, n) { return n + " 个模型"; }],
    [/^(\d+)\s+tools?$/i, function (_, n) { return n + " 个工具"; }],
    [/^(\d+)\s+servers?$/i, function (_, n) { return n + " 个服务器"; }],

    // Relative time
    [/^(\d+)\s+seconds?\s+ago$/i, function (_, n) { return n + " 秒前"; }],
    [/^(\d+)\s+minutes?\s+ago$/i, function (_, n) { return n + " 分钟前"; }],
    [/^(\d+)\s+hours?\s+ago$/i, function (_, n) { return n + " 小时前"; }],
    [/^(\d+)\s+days?\s+ago$/i, function (_, n) { return n + " 天前"; }],
    [/^(\d+)\s+weeks?\s+ago$/i, function (_, n) { return n + " 周前"; }],
    [/^(\d+)\s+months?\s+ago$/i, function (_, n) { return n + " 个月前"; }],
    [/^(\d+)\s+years?\s+ago$/i, function (_, n) { return n + " 年前"; }],
    [/^in\s+(\d+)\s+seconds?$/i, function (_, n) { return n + " 秒后"; }],
    [/^in\s+(\d+)\s+minutes?$/i, function (_, n) { return n + " 分钟后"; }],
    [/^in\s+(\d+)\s+hours?$/i, function (_, n) { return n + " 小时后"; }],
    [/^in\s+(\d+)\s+days?$/i, function (_, n) { return n + " 天后"; }],
    [/^(\d+)\s+Seconds?$/i, function (_, n) { return n + " 秒"; }],
    [/^(\d+)\s+Minutes?$/i, function (_, n) { return n + " 分钟"; }],
    [/^(\d+)\s+Hours?$/i, function (_, n) { return n + " 小时"; }],
    [/^(\d+)\s+Days?$/i, function (_, n) { return n + " 天"; }],
    [/^(\d+)\s+Weeks?$/i, function (_, n) { return n + " 周"; }],
    [/^(\d+)\s+Months?$/i, function (_, n) { return n + " 个月"; }],
    [/^(\d+)\s+Years?$/i, function (_, n) { return n + " 年"; }],
    [/^After\s+(\d+)\s+seconds?$/i, function (_, n) { return n + " 秒后"; }],
    [/^After\s+(\d+)\s+minutes?$/i, function (_, n) { return n + " 分钟后"; }],
    [/^After\s+(\d+)\s+hours?$/i, function (_, n) { return n + " 小时后"; }],
    [/^After\s+(\d+)\s+days?$/i, function (_, n) { return n + " 天后"; }],
    [/^After\s+(\d+)\s+weeks?$/i, function (_, n) { return n + " 周后"; }],
    [/^After\s+(\d+)\s+months?$/i, function (_, n) { return n + " 个月后"; }],
    [/^Last\s+(\d+)\s+days?$/i, function (_, n) { return "最近 " + n + " 天"; }],
    [/^Last\s+(\d+)\s+hours?$/i, function (_, n) { return "最近 " + n + " 小时"; }],
    [/^Last\s+(\d+)\s+months?$/i, function (_, n) { return "最近 " + n + " 个月"; }],
    [/^Keep\s+Last\s+(\d+)$/i, function (_, n) { return "保留最近 " + n + " 项"; }],

    // Version / Desktop / Display numbers
    [/^Version\s+([0-9][0-9a-zA-Z._-]*)$/, function (_, v) { return "版本 " + v; }],
    [/^Move to Desktop\s+(\d+)$/, function (_, n) { return "移至桌面 " + n; }],
    [/^Switch to Desktop\s+(\d+)$/, function (_, n) { return "切换到桌面 " + n; }],
    [/^Open Desktop\s+(\d+)$/, function (_, n) { return "打开桌面 " + n; }],
    [/^Desktop\s+(\d+)$/, function (_, n) { return "桌面 " + n; }],
    [/^Display\s+(\d+)$/, function (_, n) { return "显示器 " + n; }],
    [/^Set Volume to\s+(\d+)%$/, function (_, n) { return "将音量设为 " + n + "%"; }],

    // Common action templates with dynamic nouns
    [/^Search\s+(.+?)(\u2026|\.\.\.)$/, function (_, target, ell) {
      var t = lookupExact(target);
      if (t) return "搜索" + t + ell;
      return "搜索 " + target + ell;
    }],
    [/^Filter\s+(.+?)(\u2026|\.\.\.)$/, function (_, target, ell) {
      var t = lookupExact(target);
      if (t) return "筛选" + t + ell;
      return "筛选 " + target + ell;
    }],
    [/^Ask\s+(.+)$/, function (_, target) {
      var t = lookupExact(target);
      return "询问 " + (t || target);
    }],
    [/^Open in\s+(.+)$/, function (_, app) {
      var t = lookupExact(app);
      return "在 " + (t || app) + " 中打开";
    }],
    [/^Paste to\s+(.+)$/, function (_, app) {
      var t = lookupExact(app);
      return "粘贴到 " + (t || app);
    }],
    [/^Copied\s+(.+)$/, function (_, rest) {
      var t = translateInner(rest);
      if (t) return "复制于 " + t;
      return null;
    }],
    [/^Updated\s+(.+)$/, function (_, rest) {
      var t = translateInner(rest);
      if (t) return "更新于 " + t;
      return null;
    }],
    [/^Created\s+(.+)$/, function (_, rest) {
      var t = translateInner(rest);
      if (t) return "创建于 " + t;
      return null;
    }],
    [/^Last used\s+(.+)$/i, function (_, rest) {
      var t = translateInner(rest);
      if (t) return "上次使用：" + t;
      return null;
    }],
    [/^No\s+(.+?)\s+found\.?$/i, function (_, noun) {
      var t = lookupExact(noun) || lookupExact(noun.charAt(0).toUpperCase() + noun.slice(1));
      if (t) return "未找到" + t;
      return null;
    }],
    [/^Delete\s+["\u201C](.+?)["\u201D]\??$/, function (_, name) {
      return "删除“" + name + "”？";
    }],
    [/^Configure\s+(.+?)(\u2026|\.\.\.)?$/, function (_, target, ell) {
      var t = lookupExact(target);
      if (t) return "配置" + t + (ell || "");
      return null;
    }]
  ];

  function lookupExact(str) {
    var hit = exactMap.get(str);
    if (hit !== undefined) return hit;
    var nk = normalizeKey(str);
    hit = normMap.get(nk);
    if (hit !== undefined) return hit;
    return null;
  }

  var HAS_CJK_RE = /[\u4e00-\u9fff]/;
  var HAS_LATIN_RE = /[A-Za-z]/;
  var SKIP_STRING_RE = /^(?:https?:\/\/|raycast:\/\/|mailto:|file:\/\/|\/|~\/|\.\.?\/|[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}|#[0-9a-fA-F]{3,8})$/i;

  function translateInner(trimmed) {
    if (!trimmed || trimmed.length > 400) return null;
    if (!HAS_LATIN_RE.test(trimmed)) return null;
    if (HAS_CJK_RE.test(trimmed)) return null;
    if (SKIP_STRING_RE.test(trimmed)) return null;

    var hit = lookupExact(trimmed);
    if (hit !== null) return hit;

    for (var i = 0; i < PATTERNS.length; i++) {
      var re = PATTERNS[i][0];
      var fn = PATTERNS[i][1];
      var m = trimmed.match(re);
      if (m) {
        var res = fn.apply(null, m);
        if (res && res !== trimmed) return res;
      }
    }
    return null;
  }

  function translatePreservingSpace(str) {
    if (typeof str !== "string" || !str) return null;
    var m = str.match(/^(\s*)([\s\S]*?)(\s*)$/);
    if (!m || !m[2]) return null;
    var translated = translateInner(m[2]);
    if (!translated || translated === m[2]) return null;
    return m[1] + translated + m[3];
  }

  // User-content exclusion rules (never modify user data, code, notes, chat bodies, file names)
  var SKIP_TAGS = new Set([
    "SCRIPT", "STYLE", "NOSCRIPT", "CODE", "PRE", "KBD", "SVG", "MATH",
    "CANVAS", "VIDEO", "AUDIO", "TEXTAREA", "INPUT", "IFRAME", "OBJECT"
  ]);

  var SKIP_CLASS_SUBSTRINGS = [
    "ProseMirror",
    "xterm",
    "cm-editor",
    "chat-markdown__",
    "input-message-content__",
    "sidebar-chat-item__",
    "code-block__code",
    "code-block__pre",
    "code-syntax__",
    "diff-highlighter__",
    "unified-diff__",
    "bash-terminal-output__",
    "notes-editor__",
    "note-preview__",
    "browse-notes-menu__titleText",
    "file-system-list-item__",
    "text-file-preview__",
    "snippet-preview__",
    "snippet-editor__"
  ];

  function isElementSkipped(el) {
    var cur = el;
    while (cur && cur.nodeType === 1) {
      if (SKIP_TAGS.has(cur.tagName)) return true;
      if (cur.isContentEditable) return true;
      if (cur.getAttribute && (cur.getAttribute("data-zh-skip") === "true" || cur.getAttribute("contenteditable") === "true")) {
        return true;
      }
      var cls = typeof cur.className === "string" ? cur.className : "";
      if (cls) {
        for (var i = 0; i < SKIP_CLASS_SUBSTRINGS.length; i++) {
          if (cls.indexOf(SKIP_CLASS_SUBSTRINGS[i]) !== -1) {
            return true;
          }
        }
      }
      cur = cur.parentElement;
    }
    return false;
  }

  var TRANSLATED_ATTRS = ["placeholder", "aria-label", "title", "data-placeholder", "data-tooltip"];
  var enabled = true;
  var stats = { textNodes: 0, attrs: 0 };
  var lastWrittenText = new WeakMap();

  function translateTextNode(node) {
    if (!enabled || !node || node.nodeType !== 3) return;
    var val = node.nodeValue;
    if (!val || !HAS_LATIN_RE.test(val)) return;
    if (lastWrittenText.get(node) === val) return;
    var parent = node.parentElement;
    if (!parent || isElementSkipped(parent)) return;

    var next = translatePreservingSpace(val);
    if (next && next !== val) {
      lastWrittenText.set(node, next);
      node.nodeValue = next;
      stats.textNodes++;
    }
  }

  function translateElementAttrs(el) {
    if (!enabled || !el || el.nodeType !== 1) return;
    // Allow placeholder/aria-label/title even on INPUT/TEXTAREA, just skip inside ProseMirror/code/etc.
    var tag = el.tagName;
    if (tag === "SCRIPT" || tag === "STYLE" || tag === "SVG" || tag === "PATH") return;
    for (var i = 0; i < TRANSLATED_ATTRS.length; i++) {
      var attr = TRANSLATED_ATTRS[i];
      var val = el.getAttribute(attr);
      if (!val || !HAS_LATIN_RE.test(val)) continue;
      var next = translatePreservingSpace(val);
      if (next && next !== val) {
        origSetAttribute.call(el, attr, next);
        stats.attrs++;
      }
    }
  }

  function walkAndTranslate(root) {
    if (!enabled || !root) return;
    if (root.nodeType === 3) {
      translateTextNode(root);
      return;
    }
    if (root.nodeType === 1) {
      translateElementAttrs(root);
      if (isElementSkipped(root)) return;
    }
    var walker = document.createTreeWalker(
      root,
      NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT,
      null
    );
    var cur;
    while ((cur = walker.nextNode())) {
      if (cur.nodeType === 3) {
        translateTextNode(cur);
      } else if (cur.nodeType === 1) {
        translateElementAttrs(cur);
      }
    }
  }

  // Hook setAttribute so dynamic placeholder/aria-label/title updates are translated synchronously
  var origSetAttribute = Element.prototype.setAttribute;
  Element.prototype.setAttribute = function (name, value) {
    if (enabled && typeof name === "string" && typeof value === "string") {
      var lower = name.toLowerCase();
      if (
        lower === "placeholder" ||
        lower === "aria-label" ||
        lower === "title" ||
        lower === "data-placeholder" ||
        lower === "data-tooltip"
      ) {
        var next = translatePreservingSpace(value);
        if (next) value = next;
      }
    }
    return origSetAttribute.call(this, name, value);
  };

  // Hook HTMLInputElement / HTMLTextAreaElement placeholder setters
  function hookPlaceholderProp(proto) {
    if (!proto) return;
    var desc = Object.getOwnPropertyDescriptor(proto, "placeholder");
    if (!desc || !desc.set || !desc.configurable) return;
    Object.defineProperty(proto, "placeholder", {
      configurable: true,
      enumerable: desc.enumerable,
      get: desc.get,
      set: function (val) {
        if (enabled && typeof val === "string") {
          var next = translatePreservingSpace(val);
          if (next) val = next;
        }
        return desc.set.call(this, val);
      }
    });
  }

  try {
    hookPlaceholderProp(window.HTMLInputElement && window.HTMLInputElement.prototype);
    hookPlaceholderProp(window.HTMLTextAreaElement && window.HTMLTextAreaElement.prototype);
  } catch (_) {}

  // Inject macOS Chinese font fallback CSS (keeps Raycast Latin font first, falls back to PingFang SC)
  function setupDocument() {
    try {
      document.documentElement.lang = "zh-CN";
      if (!document.getElementById("raycast-zh-cn-style")) {
        var style = document.createElement("style");
        style.id = "raycast-zh-cn-style";
        style.textContent =
          ':root, body { font-family: "InterVariable", "Inter", -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", sans-serif; }';
        (document.head || document.documentElement).appendChild(style);
      }
    } catch (_) {}
  }

  var observer = new MutationObserver(function (mutations) {
    if (!enabled) return;
    try {
      for (var i = 0; i < mutations.length; i++) {
        var m = mutations[i];
        if (m.type === "characterData") {
          translateTextNode(m.target);
        } else if (m.type === "attributes") {
          translateElementAttrs(m.target);
        } else if (m.type === "childList" && m.addedNodes && m.addedNodes.length) {
          for (var j = 0; j < m.addedNodes.length; j++) {
            walkAndTranslate(m.addedNodes[j]);
          }
        }
      }
    } catch (_) {}
  });

  function start() {
    setupDocument();
    if (document.documentElement) {
      observer.observe(document.documentElement, {
        childList: true,
        subtree: true,
        characterData: true,
        attributes: true,
        attributeFilter: TRANSLATED_ATTRS
      });
      walkAndTranslate(document.documentElement);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start, { once: true });
    // Also attach observer immediately if documentElement already exists
    if (document.documentElement) {
      start();
    }
  } else {
    start();
  }

  window.__RAYCAST_ZH_CN__ = {
    version: "2.15.1.0-zh-CN",
    dictSize: exactMap.size,
    translate: translatePreservingSpace,
    stats: stats,
    enable: function () {
      enabled = true;
      walkAndTranslate(document.documentElement);
    },
    disable: function () {
      enabled = false;
    }
  };
})();
