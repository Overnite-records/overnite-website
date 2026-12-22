/* Sends a demo to Revenue OS (rev.clipster.com, screen Overnite, Demos). Used by script part 5 of index.html.
   sendDemo(endpoint, demo, files, say) resolves once the demo is on the list and throws an Error whose message is for the visitor.
   Files go up in pieces of 6 MB (tus protocol), so a lost connection goes on from the last piece. Pressing Send again after
   an error uses the same upload, it never starts a second demo. */
(() => {
  const PIECE = 6 * 1024 * 1024, opened = Date.now();
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const b64 = (s) => btoa(String.fromCharCode(...new TextEncoder().encode(s)));
  const fail = (text, more = {}) => Object.assign(new Error(text), more);
  /* a box no person sees: what fills it is most likely a bot. The demo is kept and marked, never thrown away */
  const trap = document.createElement('input'); Object.assign(trap, { type: 'text', tabIndex: -1, autocomplete: 'off' }); trap.setAttribute('aria-hidden', 'true');
  trap.style.cssText = 'position:absolute;left:-9999px;width:1px;height:1px;opacity:0'; trap.id = 'f-website';
  document.addEventListener('DOMContentLoaded', () => { const f = document.getElementById('demo-form'); if (f) f.append(trap); });
  let open = null;   /* the upload that is running: { mark, id, key, endpoint, bucket, uploads, urls, done } */

  const post = async (endpoint, body) => {
    let r; try { r = await fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }); }
    catch { throw fail('That did not go through. Check your connection and try again.'); }
    const answer = await r.json().catch(() => ({}));
    if (!r.ok) throw fail(answer.error || 'That did not go through. Try again in a minute.', { status: r.status, answer });
    return answer;
  };

  /* one piece, with the progress inside it */
  const patch = (url, token, blob, offset, moved) => new Promise((done, stop) => {
    const x = new XMLHttpRequest(); x.open('PATCH', url); x.timeout = 180000;
    x.setRequestHeader('Tus-Resumable', '1.0.0'); x.setRequestHeader('x-signature', token);
    x.setRequestHeader('Upload-Offset', offset); x.setRequestHeader('Content-Type', 'application/offset+octet-stream');
    x.upload.onprogress = (e) => moved(offset + e.loaded);
    x.onload = () => (x.status === 204 ? done(Number(x.getResponseHeader('Upload-Offset'))) : stop(fail('piece', { status: x.status })));
    x.onerror = x.ontimeout = () => stop(fail('piece', { status: 0 })); x.send(blob);
  });

  const upload = async (o, n, file, moved) => {
    const { path, token } = o.uploads[n];
    for (let tries = 0; ; tries++) {
      try {
        let at = 0;
        if (o.urls[n]) {   /* goes on where it stopped */
          const h = await fetch(o.urls[n], { method: 'HEAD', headers: { 'Tus-Resumable': '1.0.0', 'x-signature': token } });
          if (h.ok) at = Number(h.headers.get('Upload-Offset')) || 0; else o.urls[n] = null;
        }
        if (!o.urls[n]) {
          const meta = { bucketName: o.bucket, objectName: path, contentType: path.endsWith('.wav') ? 'audio/wav' : 'audio/mpeg' };
          const c = await fetch(o.endpoint, { method: 'POST', headers: { 'Tus-Resumable': '1.0.0', 'x-signature': token, 'Upload-Length': String(file.size), 'Upload-Metadata': Object.entries(meta).map(([k, v]) => `${k} ${b64(v)}`).join(',') } });
          if (c.status === 409) return;   /* it is there already */
          if (c.status === 413) throw fail(`${file.name} is too big. Send us a link instead.`, { final: true });
          if ([400, 401, 403].includes(c.status) && tries >= 1) { open = null; throw fail('The upload took too long. Please press Send again.', { final: true }); }   /* the address is used up */
          if (c.status !== 201) throw fail('start', { status: c.status });
          o.urls[n] = new URL(c.headers.get('Location'), o.endpoint).href;
        }
        while (at < file.size) { at = await patch(o.urls[n], token, file.slice(at, at + PIECE), at, moved); tries = 0; }
        moved(file.size); return;
      } catch (e) {
        if (e.final) throw e;
        if (tries >= 5) throw fail('The upload stopped. Check your connection and press Send again, it goes on where it stopped.');
        await wait(1000 * 2 ** tries);
      }
    }
  };

  window.sendDemo = async (endpoint, demo, files, say) => {
    const list = files.map((f) => ({ name: f.name, size: f.size })), mark = JSON.stringify([demo, list]);
    if (!open || open.mark !== mark) {
      const s = await post(endpoint, { action: 'start', ...demo, files: list, hp: trap.value, ms: Date.now() - opened });
      if (s.done) return;
      open = { ...s, mark, urls: [], sent: [] };
    }
    const all = files.reduce((n, f) => n + f.size, 0), moved = files.map((f, n) => (open.sent[n] ? f.size : 0));
    const show = () => say(`Uploading, ${Math.min(99, Math.floor(moved.reduce((a, b) => a + b, 0) / all * 100))}%. Keep this page open.`);
    for (let round = 0; round < 2; round++) {
      show();
      for (let n = 0; n < files.length; n++) if (!open.sent[n]) { await upload(open, n, files[n], (b) => { moved[n] = b; show(); }); open.sent[n] = true; }
      say('Almost done...');
      try { await post(endpoint, { action: 'finish', id: open.id, key: open.key }); open = null; return; }
      catch (e) {
        const lost = e.answer && e.answer.missing;
        if (e.status === 409 && lost && round === 0) { files.forEach((f, n) => { if (lost.includes(f.name) || lost.includes(open.uploads[n].id)) { open.sent[n] = false; open.urls[n] = null; moved[n] = 0; } }); continue; }
        if (e.status === 404 || e.status === 422) open = null;
        throw e;
      }
    }
  };
})();
