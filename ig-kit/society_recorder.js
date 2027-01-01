// Records the live app's society view (CONTENT_RULES.md section 12) as clean vertical frames.
// Run in Rajat's Chrome on https://apartmentiq.in/?society=<slug>, after the 3D view has loaded.
// It moves only the app's camera and the app's own clock. It never changes the sun, the shadows or a building.
// Tidied on 2027-01-01 from the code that recorded the first two society reels. This exact file has not been run yet.
// Labels, menus and names are separate page elements, so they are not in the frames.
(() => {
  const el = document.querySelector('canvas').parentElement;
  let f = el[Object.keys(el).find(k => k.startsWith('__reactFiber'))].return, h = f.memoizedState;
  for (let i = 0; i < 7; i++) h = h.next;
  const st = window.__st = h.memoizedState.current;
  const T = st.controls.target.toArray(), D = st.camera.position.distanceTo(st.controls.target);
  st.controls.enabled = false;
  const wait = ms => new Promise(r => setTimeout(r, ms));
  // season: 'Summer' (21 June), 'Winter' (21 December) or 'Equinox', the app's own buttons
  window.__season = async s => { [...document.querySelectorAll('button')].find(b => b.textContent.trim() === s).click(); await wait(500); };
  // m: minute of the day. The app's own slider, in 1 minute steps.
  window.__setT = async m => {
    const r = document.querySelector('input[type=range]'); r.step = 1;
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(r, m);
    r.dispatchEvent(new Event('input', { bubbles: true })); r.dispatchEvent(new Event('change', { bubbles: true }));
    await new Promise(s => requestAnimationFrame(() => requestAnimationFrame(s)));
  };
  window.__shot = (a, w, h) => {
    const [, az, e, d, t, fov] = a, R = st.renderer, C = st.camera, P = st.composer, s = Math.PI / 180;
    if (R.domElement.width !== w || R.domElement.height !== h) { R.setPixelRatio(1); R.setSize(w, h, false); P.setPixelRatio(1); P.setSize(w, h); }
    C.aspect = w / h; C.fov = fov;
    C.position.set(t[0] + d * Math.cos(e * s) * Math.sin(az * s), t[1] + d * Math.sin(e * s), t[2] + d * Math.cos(e * s) * Math.cos(az * s));
    C.lookAt(...t); C.updateProjectionMatrix(); C.updateMatrixWorld(true); P.render(); return R.domElement;
  };
  // c: {m, az, el, d, y, ox, oz, fov}. Each may be one number or [start, end]. az: 0 south, 90 east, -90 west.
  window.__def = (c, u) => {
    const e = u * u * (3 - 2 * u) * .35 + u * .65, L = p => Array.isArray(p) ? p[0] + (p[1] - p[0]) * e : p;
    return [L(c.m), L(c.az), L(c.el), D * L(c.d), [T[0] + (c.ox || 0), L(c.y), T[2] + (c.oz || 0)], c.fov || 35];
  };
  window.__sheet = async list => {
    document.getElementById('aiqsh')?.remove();
    const o = document.createElement('div'); o.id = 'aiqsh';
    o.style.cssText = 'position:fixed;inset:0;background:#000;z-index:99999;display:flex;gap:4px'; document.body.appendChild(o);
    for (const [season, c, u] of list) {
      if (season) await __season(season);
      const a = __def(c, u); await __setT(a[0]); const s = __shot(a, 1080, 1920), k = document.createElement('canvas');
      k.width = Math.min(480, Math.floor(innerWidth / list.length) - 5); k.height = Math.round(k.width * 16 / 9);
      k.getContext('2d').drawImage(s, 0, 0, k.width, k.height); o.appendChild(k);
    }
  };
  // Stops the app's own redraw loop so recording is about twice as fast. Reload the page to get it back.
  window.__stop = () => { const id = requestAnimationFrame(() => {}); for (let j = id - 50; j <= id + 1; j++) cancelAnimationFrame(j); };
  // Records n frames and keeps them in the page's cache under `name`.
  window.__rec = async (name, c, n) => {
    const P = window.__p = { name, n, i: 0, done: false };
    try {
      const k = new OffscreenCanvas(1080, 1920), g = k.getContext('2d'), parts = []; g.imageSmoothingQuality = 'high';
      for (let i = 0; i < n; i++) {
        const a = __def(c, n > 1 ? i / (n - 1) : 0); await __setT(a[0]);
        g.drawImage(__shot(a, 1620, 2880), 0, 0, 1080, 1920);
        parts.push(await k.convertToBlob({ type: 'image/jpeg', quality: .85 })); P.i = i + 1;
      }
      await (await caches.open('aiqrec')).put('/__aiq/' + name, new Response(new Blob(parts))); P.done = true;
    } catch (e) { P.err = String(e); }
  };
  window.__fin = async () => { const t = Date.now(); while (!__p.done && !__p.err && Date.now() - t < 30000) await wait(400); return JSON.stringify(__p); };
  // Packs the kept takes, in `order`, into one H.264 file and shows a link to click. One download, not many.
  window.__pack = async (order, file) => {
    const E = window.__e = { i: 0, done: false, map: [] };
    try {
      const c = await caches.open('aiqrec'), out = []; let n = 0;
      const enc = new VideoEncoder({ output: ch => { const b = new Uint8Array(ch.byteLength); ch.copyTo(b); out.push(b); }, error: e => { E.err = String(e); } });
      enc.configure({ codec: 'avc1.640033', width: 1080, height: 1920, bitrate: 11500000, framerate: 24, avc: { format: 'annexb' }, latencyMode: 'quality' });
      for (const nm of order) {
        const u = new Uint8Array(await (await c.match('/__aiq/' + nm)).arrayBuffer()); let s = 0, k = 0;
        for (let i = 2; i < u.length; i++) if (u[i] === 0xD9 && u[i - 1] === 0xFF && (i === u.length - 1 || (u[i + 1] === 0xFF && u[i + 2] === 0xD8))) {
          const bm = await createImageBitmap(new Blob([u.subarray(s, i + 1)], { type: 'image/jpeg' }));
          const v = new VideoFrame(bm, { timestamp: Math.round(n * 1e6 / 24) }); enc.encode(v, { keyFrame: k % 24 === 0 }); v.close(); bm.close();
          s = i + 1; k++; n++; E.i = n; while (enc.encodeQueueSize > 8) await wait(10);
        }
        E.map.push([nm, k]);
      }
      await enc.flush(); const b = new Blob(out, { type: 'application/octet-stream' }), l = document.createElement('a');
      l.href = URL.createObjectURL(b); l.download = file; l.textContent = 'SAVE RECORDING';
      l.style.cssText = 'position:fixed;left:500px;top:300px;padding:30px;background:#fff;color:#000;font-size:40px;z-index:999999'; document.body.appendChild(l);
      E.size = b.size; E.done = true;
    } catch (x) { E.err = String(x); }
  };
})();
