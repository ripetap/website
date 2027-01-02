/* XU Ecosystem Shared Shell Runtime (v1)
 * Cross-subdomain theme/lang cookie sync, ecosystem switcher, and federated Cmd+K search.
 */
(function () {
  var THEME_KEY = 'xu-theme';
  var LANG_KEY = 'xu-lang';
  var ECO_CACHE_KEY = 'xu-ecosystem-v1';

  function cookieDomainAttr() {
    var host = (window.location && window.location.hostname) || '';
    if (host === 'xulang.org' || host.endsWith('.xulang.org')) {
      return '; Domain=.xulang.org; Secure';
    }
    return '';
  }

  function readCookie(name) {
    try {
      var escaped = name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      var m = (document.cookie || '').match(new RegExp('(?:^|;\\s*)' + escaped + '=([^;]+)'));
      return m ? decodeURIComponent(m[1]) : '';
    } catch (_) {
      return '';
    }
  }

  function writeCookie(name, value) {
    var dom = cookieDomainAttr();
    try {
      if (dom) {
        document.cookie = name + '=; Max-Age=0; Path=/; SameSite=Lax';
      }
      document.cookie = name + '=' + encodeURIComponent(value) +
        '; Path=/; Max-Age=31536000; SameSite=Lax' + dom;
    } catch (_) {}
  }

  function saveTheme(theme) {
    try { localStorage.setItem(THEME_KEY, theme); } catch (_) {}
    writeCookie(THEME_KEY, theme);
  }

  function saveLang(lang) {
    try { localStorage.setItem(LANG_KEY, lang); } catch (_) {}
    writeCookie(LANG_KEY, lang);
  }

  function currentLang() {
    var htmlLang = (document.documentElement.getAttribute('lang') || 'en').toLowerCase();
    return htmlLang.startsWith('zh') ? 'zh' : 'en';
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    var btn = document.getElementById('xu-theme-toggle');
    if (btn) {
      var isZh = currentLang() === 'zh';
      var isLight = theme === 'light';
      btn.setAttribute('aria-pressed', String(isLight));
      btn.setAttribute('aria-label', isZh ? (isLight ? '切换暗色模式' : '切换亮色模式') : (isLight ? 'Switch to dark theme' : 'Switch to light theme'));
      var lbl = btn.querySelector('.xu-theme-icon');
      if (lbl) lbl.textContent = isLight ? '☀' : '☾';
      var txt = btn.querySelector('.xu-ctl-label');
      if (txt) txt.textContent = isZh ? (isLight ? '浅色' : '深色') : (isLight ? 'Light' : 'Dark');
    }
  }

  // Initial theme reconciliation (cookie takes priority over origin localStorage for cross-subdomain sync)
  var cookieTheme = readCookie(THEME_KEY);
  var lsTheme = '';
  try { lsTheme = localStorage.getItem(THEME_KEY) || ''; } catch (_) {}
  var reconciledTheme = (cookieTheme === 'light' || cookieTheme === 'dark') ? cookieTheme : ((lsTheme === 'light' || lsTheme === 'dark') ? lsTheme : '');
  if (reconciledTheme && document.documentElement.getAttribute('data-theme') !== reconciledTheme) {
    applyTheme(reconciledTheme);
  } else if (document.documentElement.getAttribute('data-theme') !== 'light' && document.documentElement.getAttribute('data-theme') !== 'dark') {
    applyTheme(reconciledTheme || 'dark');
  }
  if (cookieTheme === 'light' || cookieTheme === 'dark') {
    try { localStorage.setItem(THEME_KEY, cookieTheme); } catch (_) {}
  }

  window.addEventListener('pageshow', function () {
    var ct = readCookie(THEME_KEY);
    if ((ct === 'light' || ct === 'dark') && document.documentElement.getAttribute('data-theme') !== ct) {
      try { localStorage.setItem(THEME_KEY, ct); } catch (_) {}
      applyTheme(ct);
    }
  });

  document.addEventListener('DOMContentLoaded', function () {
    applyTheme(document.documentElement.getAttribute('data-theme') || 'dark');

    var themeBtn = document.getElementById('xu-theme-toggle');
    if (themeBtn) {
      themeBtn.addEventListener('click', function () {
        var next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
        saveTheme(next);
        applyTheme(next);
      });
    }

    var langBtn = document.getElementById('xu-lang-toggle');
    if (langBtn) {
      langBtn.addEventListener('click', function () {
        var target = langBtn.getAttribute('data-lang') || (currentLang() === 'zh' ? 'en' : 'zh');
        saveLang(target);
      });
    }

    // Mobile drawer
    var mobBtn = document.getElementById('xu-mobile-toggle');
    var drawer = document.getElementById('xu-mobile-drawer');
    if (mobBtn && drawer) {
      mobBtn.addEventListener('click', function () {
        var open = drawer.hidden;
        drawer.hidden = !open;
        mobBtn.setAttribute('aria-expanded', String(open));
      });
    }

    // Ecosystem Switcher dropdown + live version refresh
    var ecoBtn = document.getElementById('xu-eco-btn');
    var ecoMenu = document.getElementById('xu-eco-menu');
    if (ecoBtn && ecoMenu) {
      function setEco(open) {
        ecoMenu.hidden = !open;
        ecoBtn.setAttribute('aria-expanded', String(open));
      }
      ecoBtn.addEventListener('click', function (e) {
        e.stopPropagation();
        setEco(ecoMenu.hidden);
      });
      document.addEventListener('click', function (e) {
        if (!ecoMenu.hidden && !ecoMenu.contains(e.target) && !ecoBtn.contains(e.target)) {
          setEco(false);
        }
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && !ecoMenu.hidden) {
          setEco(false);
          ecoBtn.focus();
        }
      });

      function hydrateVersions(eco) {
        if (!eco || !Array.isArray(eco.sites)) return;
        eco.sites.forEach(function (site) {
          if (!site.id || !site.version) return;
          var el = ecoMenu.querySelector('[data-eco-ver="' + site.id + '"]');
          if (el) el.textContent = 'v' + site.version;
        });
      }

      try {
        var cached = sessionStorage.getItem(ECO_CACHE_KEY);
        if (cached) hydrateVersions(JSON.parse(cached));
      } catch (_) {}

      if (typeof window.fetch === 'function') {
        window.fetch('https://xulang.org/ecosystem.json', { mode: 'cors' })
          .then(function (r) { return r && r.ok ? r.json() : null; })
          .then(function (data) {
            if (!data || !Array.isArray(data.sites)) return;
            hydrateVersions(data);
            try { sessionStorage.setItem(ECO_CACHE_KEY, JSON.stringify(data)); } catch (_) {}
          })
          .catch(function () {});
      }
    }

    // Federated Cmd+K / Ctrl+K Search
    var searchBtn = document.getElementById('xu-search-btn');
    if (searchBtn && typeof HTMLDialogElement === 'function') {
      var isZh = currentLang() === 'zh';
      var siteId = document.documentElement.getAttribute('data-product') || 'site';
      var dialog = document.createElement('dialog');
      dialog.className = 'xu-search-dialog';
      dialog.setAttribute('aria-label', isZh ? '全局生态搜索' : 'Global ecosystem search');
      dialog.innerHTML =
        '<div class="xu-search-head">' +
        '<input type="search" id="xu-search-input" autocomplete="off" spellcheck="false" placeholder="' +
        (isZh ? '搜索当前站点文档、标准库与 Xu 全生态…' : 'Search this site, Xu docs, APIs & ecosystem…') + '">' +
        '<button type="button" class="xu-ctl-btn" data-close>Esc</button>' +
        '</div>' +
        '<div class="xu-search-scopes">' +
        '<button type="button" class="is-active" data-scope="all">' + (isZh ? '全部' : 'All') + '</button>' +
        '<button type="button" data-scope="local">' + (isZh ? '当前站' : 'This site') + '</button>' +
        '<button type="button" data-scope="ecosystem">' + (isZh ? '全生态' : 'Ecosystem') + '</button>' +
        '<button type="button" data-scope="doc">' + (isZh ? '文档' : 'Docs') + '</button>' +
        '</div>' +
        '<ul class="xu-search-results" id="xu-search-results"></ul>';
      document.body.appendChild(dialog);

      var input = dialog.querySelector('#xu-search-input');
      var list = dialog.querySelector('#xu-search-results');
      var scopeBtns = dialog.querySelectorAll('.xu-search-scopes button');
      var scope = 'all';
      var selected = 0;
      var entries = [];
      var loaded = false;

      function loadIndexes() {
        if (loaded || typeof window.fetch !== 'function') return;
        loaded = true;
        var lang = isZh ? 'zh' : 'en';
        var localReq = window.fetch('/search-index-' + lang + '.json')
          .then(function (r) { return r && r.ok ? r.json() : []; })
          .catch(function () { return []; });
        var hubReq = window.fetch('https://xulang.org/search-index-' + lang + '.json', { mode: 'cors' })
          .then(function (r) { return r && r.ok ? r.json() : []; })
          .catch(function () { return []; });
        Promise.all([localReq, hubReq]).then(function (res) {
          var seen = Object.create(null);
          var merged = [];
          (res[0] || []).forEach(function (item) {
            item._local = true;
            var key = (item.href || '') + '|' + (item.title || '');
            if (!seen[key]) { seen[key] = true; merged.push(item); }
          });
          (res[1] || []).forEach(function (item) {
            if (!item || !item.href) return;
            var href = item.href.indexOf('http') === 0 ? item.href : ('https://xulang.org' + (item.href.charAt(0) === '/' ? '' : '/') + item.href);
            var copy = { title: item.title, desc: item.desc, category: item.category, site: item.site || 'XU', href: href, _local: false };
            var key = copy.href + '|' + copy.title;
            if (!seen[key]) { seen[key] = true; merged.push(copy); }
          });
          entries = merged;
          renderResults();
        });
      }

      function renderResults() {
        var q = (input.value || '').trim().toLowerCase();
        var terms = q ? q.split(/\s+/) : [];
        var filtered = entries.filter(function (e) {
          if (scope === 'local' && !e._local) return false;
          if (scope === 'ecosystem' && e.category !== 'ecosystem' && e._local) return false;
          if (scope === 'doc' && e.category !== 'doc') return false;
          if (!terms.length) return true;
          var hay = ((e.title || '') + ' ' + (e.desc || '') + ' ' + (e.site || '') + ' ' + (e.href || '')).toLowerCase();
          return terms.every(function (t) { return hay.indexOf(t) !== -1; });
        }).slice(0, 28);

        list.replaceChildren();
        if (!filtered.length) {
          var empty = document.createElement('li');
          empty.className = 'xu-search-empty';
          empty.textContent = isZh ? '未找到匹配结果。' : 'No matching results.';
          list.appendChild(empty);
          selected = -1;
          return;
        }
        selected = 0;
        filtered.forEach(function (item, idx) {
          var li = document.createElement('li');
          if (idx === 0) li.classList.add('is-selected');
          var a = document.createElement('a');
          a.href = item.href;
          var top = document.createElement('div');
          top.className = 'xu-search-row-top';
          var badge = document.createElement('span');
          badge.className = 'xu-search-badge';
          badge.textContent = item.site || (item._local ? siteId.toUpperCase() : 'XU');
          var title = document.createElement('span');
          title.className = 'xu-search-title';
          title.textContent = item.title || item.href;
          top.appendChild(badge);
          top.appendChild(title);
          var desc = document.createElement('div');
          desc.className = 'xu-search-desc';
          desc.textContent = item.desc || '';
          a.appendChild(top);
          a.appendChild(desc);
          a.addEventListener('click', function () { dialog.close(); });
          li.appendChild(a);
          list.appendChild(li);
        });
      }

      function openSearch() {
        loadIndexes();
        if (!dialog.open) dialog.showModal();
        renderResults();
        input.focus();
      }

      searchBtn.addEventListener('click', openSearch);
      dialog.querySelector('[data-close]').addEventListener('click', function () { dialog.close(); });
      dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });
      input.addEventListener('input', renderResults);
      scopeBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
          scope = btn.getAttribute('data-scope') || 'all';
          scopeBtns.forEach(function (b) { b.classList.toggle('is-active', b === btn); });
          renderResults();
        });
      });
      input.addEventListener('keydown', function (e) {
        var items = list.querySelectorAll('li a');
        if (!items.length) return;
        if (e.key === 'ArrowDown') {
          e.preventDefault();
          selected = (selected + 1) % items.length;
        } else if (e.key === 'ArrowUp') {
          e.preventDefault();
          selected = (selected - 1 + items.length) % items.length;
        } else if (e.key === 'Enter' && selected >= 0 && items[selected]) {
          e.preventDefault();
          items[selected].click();
          return;
        } else {
          return;
        }
        list.querySelectorAll('li').forEach(function (li, i) { li.classList.toggle('is-selected', i === selected); });
      });
      document.addEventListener('keydown', function (e) {
        if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
          e.preventDefault();
          openSearch();
        }
      });
    }

    // Showcase tab switcher (accessible keyboard + click)
    document.querySelectorAll('[data-xu-tabs]').forEach(function (root) {
      var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
      var panels = Array.prototype.slice.call(root.querySelectorAll('[role="tabpanel"]'));
      if (!tabs.length) return;
      function activate(tab, moveFocus) {
        var targetId = tab.getAttribute('data-tab-target');
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute('aria-selected', on ? 'true' : 'false');
          t.setAttribute('tabindex', on ? '0' : '-1');
        });
        panels.forEach(function (p) {
          p.hidden = p.id !== targetId;
        });
        if (moveFocus) tab.focus();
      }
      tabs.forEach(function (tab, idx) {
        tab.addEventListener('click', function () { activate(tab, false); });
        tab.addEventListener('keydown', function (e) {
          if (e.key === 'ArrowRight') {
            e.preventDefault();
            activate(tabs[(idx + 1) % tabs.length], true);
          } else if (e.key === 'ArrowLeft') {
            e.preventDefault();
            activate(tabs[(idx - 1 + tabs.length) % tabs.length], true);
          }
        });
      });
    });

    // OS-aware direct download hub & copy-command buttons
    function formatDlSize(bytes) {
      if (!bytes || bytes <= 0) return '';
      if (bytes < 1048576) return Math.max(1, Math.round(bytes / 1024)) + ' KB';
      return (bytes / 1048576).toFixed(1) + ' MB';
    }

    function detectClientTarget() {
      var ua = (navigator.userAgent || '').toLowerCase();
      var plat = (navigator.platform || '').toLowerCase();
      var os = '';
      if (ua.indexOf('win') !== -1 || plat.indexOf('win') !== -1) os = 'windows';
      else if (ua.indexOf('mac') !== -1 || plat.indexOf('mac') !== -1) os = 'macos';
      else if (ua.indexOf('linux') !== -1 || plat.indexOf('linux') !== -1 || ua.indexOf('x11') !== -1) os = 'linux';

      function guessArchFromUa() {
        if (/(arm64|aarch64|armv8)/.test(ua)) return 'arm64';
        if (/(x86_64|win64|wow64|amd64)/.test(ua)) return 'x64';
        if (os === 'macos') {
          try {
            var c = document.createElement('canvas');
            var gl = c.getContext('webgl') || c.getContext('experimental-webgl');
            if (gl) {
              var dbg = gl.getExtension('WEBGL_debug_renderer_info');
              var ren = dbg ? String(gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) || '') : '';
              if (/apple\s*(m\d|gpu)/i.test(ren)) return 'arm64';
              if (/intel|amd|radeon/i.test(ren)) return 'x64';
            }
          } catch (_) {}
          return 'arm64';
        }
        return 'x64';
      }

      if (navigator.userAgentData && typeof navigator.userAgentData.getHighEntropyValues === 'function') {
        return navigator.userAgentData.getHighEntropyValues(['architecture', 'platform']).then(function (info) {
          var p = String(info.platform || '').toLowerCase();
          var dOs = os;
          if (p.indexOf('win') !== -1) dOs = 'windows';
          else if (p.indexOf('mac') !== -1) dOs = 'macos';
          else if (p.indexOf('linux') !== -1) dOs = 'linux';
          if (!dOs) return '';
          var arch = String(info.architecture || '').toLowerCase();
          var dArch = arch.indexOf('arm') !== -1 ? 'arm64' : (arch.indexOf('x86') !== -1 ? 'x64' : guessArchFromUa());
          return dOs + '-' + dArch;
        }).catch(function () {
          return os ? os + '-' + guessArchFromUa() : '';
        });
      }
      return Promise.resolve(os ? os + '-' + guessArchFromUa() : '');
    }

    document.querySelectorAll('[data-xu-dl-root]').forEach(function (root) {
      var manifestEl = root.querySelector('.xu-dl-manifest');
      var primaryLink = root.querySelector('[data-xu-dl-primary]');
      var primaryLabel = root.querySelector('[data-xu-dl-primary-label]');
      var metaEl = root.querySelector('[data-xu-dl-meta]');
      if (!manifestEl || !primaryLink) return;
      var manifest = {};
      try { manifest = JSON.parse(manifestEl.textContent || '{}'); } catch (_) {}
      var prefix = root.getAttribute('data-dl-prefix') || 'Download';
      var ver = root.getAttribute('data-dl-version') || '';
      var repo = root.getAttribute('data-dl-repo') || '';
      var detectedKey = '';

      function applyChoice(targetKey) {
        var entry = manifest[targetKey];
        if (!entry) {
          var osPrefix = targetKey.split('-')[0] + '-';
          Object.keys(manifest).some(function (k) {
            if (k.indexOf(osPrefix) === 0) { entry = manifest[k]; return true; }
            return false;
          });
        }
        if (!entry) return;
        primaryLink.href = entry.url;
        if (primaryLabel) primaryLabel.textContent = prefix + ' ' + entry.label;
        if (metaEl) {
          var parts = [entry.file];
          if (entry.size) parts.push(entry.size);
          if (ver) parts.push('v' + ver);
          metaEl.textContent = parts.join(' · ');
        }
        root.querySelectorAll('.xu-dl-card[data-dl-os]').forEach(function (card) {
          card.classList.toggle('is-detected', card.getAttribute('data-dl-os') === entry.os);
        });
      }

      detectClientTarget().then(function (targetKey) {
        if (!targetKey) return;
        detectedKey = targetKey;
        applyChoice(targetKey);
      });

      if (repo && typeof window.fetch === 'function') {
        var cacheKey = 'xu-dl-rel-' + repo;
        function applyLiveRelease(rel) {
          if (!rel || !Array.isArray(rel.assets) || !rel.assets.length) return;
          var byName = Object.create(null);
          rel.assets.forEach(function (a) {
            if (a && a.name && a.browser_download_url) byName[a.name] = a;
          });
          var newTag = rel.tag_name || ('v' + ver);
          var newVer = newTag.replace(/^v/, '');
          var oldVer = ver;
          ver = newVer;
          Object.keys(manifest).forEach(function (k) {
            var e = manifest[k];
            var candidate = oldVer ? e.file.split(oldVer).join(newVer) : e.file;
            var hit = byName[candidate] || byName[e.file];
            if (hit) {
              e.file = hit.name;
              e.url = hit.browser_download_url;
              e.size = formatDlSize(hit.size);
            }
          });
          root.querySelectorAll('.xu-dl-chip[title]').forEach(function (chip) {
            var oldName = chip.getAttribute('title') || '';
            var candidate = oldVer ? oldName.split(oldVer).join(newVer) : oldName;
            var hit = byName[candidate] || byName[oldName];
            if (!hit) return;
            chip.href = hit.browser_download_url;
            chip.setAttribute('title', hit.name);
            var sizeStr = formatDlSize(hit.size);
            var szEl = chip.querySelector('.xu-dl-size');
            if (sizeStr) {
              if (!szEl) {
                szEl = document.createElement('span');
                szEl.className = 'xu-dl-size';
                chip.appendChild(szEl);
              }
              szEl.textContent = sizeStr;
            }
          });
          if (detectedKey) applyChoice(detectedKey);
        }

        try {
          var raw = sessionStorage.getItem(cacheKey);
          if (raw) {
            var parsed = JSON.parse(raw);
            if (parsed && Date.now() - parsed.ts < 600000 && parsed.data) {
              applyLiveRelease(parsed.data);
              return;
            }
          }
        } catch (_) {}

        window.fetch('https://api.github.com/repos/' + repo + '/releases/latest', {
          headers: { Accept: 'application/vnd.github+json' }
        }).then(function (r) { return r && r.ok ? r.json() : null; })
          .then(function (data) {
            if (!data || !data.tag_name) return;
            try { sessionStorage.setItem(cacheKey, JSON.stringify({ ts: Date.now(), data: data })); } catch (_) {}
            applyLiveRelease(data);
          }).catch(function () {});
      }
    });

    document.querySelectorAll('[data-xu-copy]').forEach(function (btn) {
      var text = btn.getAttribute('data-xu-copy') || '';
      var lbl = btn.querySelector('span');
      var orig = lbl ? lbl.textContent : '';
      var isZh = currentLang() === 'zh';
      function markCopied() {
        btn.classList.add('is-copied');
        if (lbl) lbl.textContent = isZh ? '已复制' : 'Copied';
        setTimeout(function () {
          btn.classList.remove('is-copied');
          if (lbl) lbl.textContent = orig;
        }, 1800);
      }
      btn.addEventListener('click', function () {
        if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
          navigator.clipboard.writeText(text).then(markCopied).catch(function () {
            try {
              var ta = document.createElement('textarea');
              ta.value = text;
              ta.style.position = 'fixed';
              ta.style.opacity = '0';
              document.body.appendChild(ta);
              ta.select();
              document.execCommand('copy');
              document.body.removeChild(ta);
              markCopied();
            } catch (_) {}
          });
        }
      });
    });
  });
})();
