// Keep the displayed version aligned with the installed extension manifest.
(() => {
  for (const api of [globalThis.browser, globalThis.chrome]) {
    try {
      const version = api?.runtime?.getManifest?.()?.version;
      if (typeof version !== 'string' || !/^\d+(?:\.\d+){1,3}$/.test(version)) continue;
      const header = document.getElementById('headerVersion');
      if (header) header.textContent = `M / ${version}`;
      break;
    } catch (_) { /* Keep the packaged version if runtime access is unavailable. */ }
  }
})();
