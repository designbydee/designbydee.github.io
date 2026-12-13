#!/usr/bin/env python3
"""Password-protect the portfolio.

Encrypts deepti-portfolio.html (AES-256 with a key derived from your password via
PBKDF2-SHA256, 600,000 rounds) and writes deepti-portfolio-locked.html: a page that
asks for the password and unlocks the portfolio in the visitor's browser.

Usage:
    python3 lock-portfolio.py [input.html] [output.html]

The password is typed at a hidden prompt and never stored anywhere.
"""
import base64
import getpass
import os
import subprocess
import sys
from pathlib import Path

ITERATIONS = 600_000
HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "deepti-portfolio.html"
out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "deepti-portfolio-locked.html"

if not src.exists():
    sys.exit(f"Can't find {src}. Put this script next to your portfolio file, or pass its path.")

password = os.environ.get("PORTFOLIO_PASSWORD")
if not password:
    password = getpass.getpass("Choose a password: ")
    if len(password) < 8:
        sys.exit("Use at least 8 characters. Nothing was written.")
    if getpass.getpass("Type it again: ") != password:
        sys.exit("The two passwords don't match. Nothing was written.")

env = dict(os.environ, LOCK_PW=password)
result = subprocess.run(
    ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", str(ITERATIONS), "-md", "sha256", "-salt", "-pass", "env:LOCK_PW"],
    input=src.read_bytes(), capture_output=True, env=env,
)
if result.returncode != 0:
    sys.exit("openssl failed: " + result.stderr.decode(errors="replace"))
payload = base64.b64encode(result.stdout).decode()

TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Deepti Product Design</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cabin:wght@600;700&family=Caveat:wght@600&family=Instrument+Sans:wght@400;500;600&display=swap">
<style>
:root { --canvas:#FFFFFF; --dot:#D5D7DD; --surface:#FFFFFF; --ink:#1D2018; --muted:#5E6259; --line:#E4E5E1; --orange:#DD6B12; --coral:#D2442B; --green:#1C9A52; --on-ink:#FFFFFF; --sticky:#FFD84D; }
@media (prefers-color-scheme: dark) { :root { --canvas:#131416; --dot:#2A2C2B; --surface:#1F2123; --ink:#ECF5D5; --muted:#A4A79F; --line:#2C2E30; --orange:#EF9449; --coral:#E66A51; --green:#7BD389; --on-ink:#131416; color-scheme: dark; } }
* { box-sizing: border-box; }
html, body { height: 100%; }
body { margin: 0; display: grid; place-items: center; padding: max(16px, env(safe-area-inset-left, 0px)); font: 400 1rem/1.5 "Instrument Sans", system-ui, sans-serif; color: var(--ink);
  background: var(--canvas) radial-gradient(circle, var(--dot) 1.3px, transparent 1.7px) 11px 11px / 22px 22px; }
.card { position: relative; width: min(100%, 400px); background: var(--surface); border: 1px solid var(--line); border-radius: 20px; padding: 2rem 1.6rem 1.6rem; box-shadow: 0 10px 30px rgba(0,0,0,.08); text-align: center; }
.avatar { width: 60px; height: 60px; margin: 0 auto 1rem; border-radius: 18px; background: var(--orange); color: #fff; display: grid; place-items: center; font: 700 1.8rem/1 Cabin, system-ui, sans-serif; transform: rotate(-4deg); }
h1 { font: 700 1.6rem/1.15 Cabin, system-ui, sans-serif; margin: 0 0 .4rem; }
p { margin: 0; color: var(--muted); }
form { display: flex; flex-direction: column; gap: .7rem; margin-top: 1.4rem; text-align: left; }
label { font-weight: 600; font-size: .9rem; }
input { font: inherit; padding: .8rem .9rem; border-radius: 10px; border: 1.5px solid var(--line); background: var(--canvas); color: var(--ink); }
input:focus { outline: none; border-color: var(--orange); }
button { font: 600 .95rem/1 "Instrument Sans", system-ui, sans-serif; padding: .85rem 1rem; border-radius: 10px; border: 0; background: var(--ink); color: var(--on-ink); cursor: pointer; transition: transform .15s, box-shadow .15s; }
button:hover { transform: translateY(-2px); box-shadow: 3px 3px 0 var(--orange); }
button:disabled { opacity: .6; cursor: progress; transform: none; box-shadow: none; }
.err { color: var(--coral); font-size: .9rem; min-height: 1.3em; }
.sticky { position: absolute; right: -18px; top: -26px; width: 128px; padding: .6rem .7rem; background: var(--sticky); color: #2A2510; font: 600 1.05rem/1.1 Caveat, cursive; text-align: left; transform: rotate(6deg); border-radius: 2px 2px 12px 2px; box-shadow: 0 8px 14px -6px rgba(0,0,0,.3); }
@media (max-width: 480px) { .sticky { display: none; } }
.shake { animation: shake .35s; }
@keyframes shake { 25% { transform: translateX(-6px); } 50% { transform: translateX(6px); } 75% { transform: translateX(-3px); } }
@media (prefers-reduced-motion: reduce) { .shake { animation: none; } }
</style>
</head>
<body>
<main class="card" id="card">
  <div class="sticky" aria-hidden="true">psst, ask me for the password</div>
  <div class="avatar" aria-hidden="true">D</div>
  <h1>This portfolio is private</h1>
  <p>Enter the password Deepti shared with you.</p>
  <form id="f">
    <label for="pw">Password</label>
    <input id="pw" type="password" autocomplete="current-password" required autofocus>
    <div class="err" id="err" role="alert"></div>
    <button id="go" type="submit">Unlock portfolio</button>
  </form>
</main>
<script>
const PAYLOAD = "__PAYLOAD__";
const ITER = __ITER__;
const f = document.getElementById('f'), pw = document.getElementById('pw'), err = document.getElementById('err'), go = document.getElementById('go'), card = document.getElementById('card');
f.addEventListener('submit', async (e) => {
  e.preventDefault();
  err.textContent = '';
  if (!window.crypto || !crypto.subtle) { err.textContent = "This browser can't unlock the page here. Open it from an https:// address or as a local file."; return; }
  go.disabled = true; go.textContent = 'Unlocking…';
  try {
    const raw = Uint8Array.from(atob(PAYLOAD), c => c.charCodeAt(0));
    const salt = raw.slice(8, 16), data = raw.slice(16);
    const base = await crypto.subtle.importKey('raw', new TextEncoder().encode(pw.value), 'PBKDF2', false, ['deriveBits']);
    const bits = new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', salt, iterations: ITER, hash: 'SHA-256' }, base, 384));
    const key = await crypto.subtle.importKey('raw', bits.slice(0, 32), 'AES-CBC', false, ['decrypt']);
    const plain = await crypto.subtle.decrypt({ name: 'AES-CBC', iv: bits.slice(32, 48) }, key, data);
    const html = new TextDecoder('utf-8', { fatal: true }).decode(plain);
    if (!/^\s*<!doctype html>/i.test(html)) throw new Error('bad');
    document.open(); document.write(html); document.close();
  } catch (x) {
    err.textContent = "That password didn't work. Check it and try again.";
    card.classList.remove('shake'); void card.offsetWidth; card.classList.add('shake');
    go.disabled = false; go.textContent = 'Unlock portfolio'; pw.select();
  }
});
</script>
</body>
</html>
"""

out.write_text(TEMPLATE.replace("__PAYLOAD__", payload).replace("__ITER__", str(ITERATIONS)), encoding="utf-8")
print(f"Locked portfolio written to {out}")
