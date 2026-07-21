from flask import Flask, request, make_response, redirect, render_template_string
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64

app = Flask(__name__)

KEY = get_random_bytes(16)

FLAG = open('/root/flag.txt').read().strip()

def make_cookie(username):
    """
    Encrypts a profile string using AES-128-CBC.

    Username is clamped to exactly 7 chars so block boundaries are fixed:

      Block 1  (bytes  0-15): "username=AAAAAAA"
      Block 2  (bytes 16-31): ";isadmin=0;end=1"
      Block 3  (bytes 32-47): PKCS7 padding

    Cookie format: base64( IV[16] | C1[16] | C2[16] | C3[16] )
    """
    username = (username[:7]).ljust(7, '_')
    plaintext = f"username={username};isadmin=0;end=1"
    iv        = get_random_bytes(16)
    cipher    = AES.new(KEY, AES.MODE_CBC, iv)
    ct        = cipher.encrypt(pad(plaintext.encode(), AES.block_size))
    return base64.b64encode(iv + ct).decode()


def read_cookie(cookie_b64):
    """
    Decrypts and parses a profile cookie.
    Returns a dict of key=value pairs.
    Uses latin-1 to survive bit-flipped garbage bytes.
    """
    try:
        raw    = base64.b64decode(cookie_b64)
        iv, ct = raw[:16], raw[16:]
        cipher = AES.new(KEY, AES.MODE_CBC, iv)
        pt     = unpad(cipher.decrypt(ct), AES.block_size).decode('latin-1')
        data   = {}
        for pair in pt.split(';'):
            if '=' in pair:
                k, v = pair.split('=', 1)
                data[k.strip()] = v.strip()
        return data
    except Exception:
        return {}

BASE_STYLE = """
<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: 'Courier New', monospace;
  background: #0f0f1a;
  color: #cdd6f4;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 60px 20px;
}
h1  { color: #89b4fa; font-size: 1.5rem; margin-bottom: 4px; }
.sub { color: #6c7086; font-size: 0.8rem; margin-bottom: 40px; }
.card {
  background: #1e1e2e;
  border: 1px solid #313244;
  border-radius: 10px;
  padding: 28px 32px;
  width: 100%;
  max-width: 580px;
  margin-bottom: 18px;
}
.card h2 { font-size: 0.85rem; color: #6c7086; margin-bottom: 14px;
           text-transform: uppercase; letter-spacing: .08em; }
label   { display: block; font-size: 0.8rem; color: #a6adc8; margin-bottom: 6px; }
input   {
  width: 100%; background: #313244; color: #cdd6f4;
  border: 1px solid #45475a; padding: 9px 12px;
  border-radius: 6px; font-family: monospace; font-size: 0.9rem; margin-bottom: 14px;
}
button  {
  background: #89b4fa; color: #1e1e2e; border: none;
  padding: 9px 22px; border-radius: 6px;
  cursor: pointer; font-weight: bold; font-size: 0.9rem;
}
.mono   { font-family: monospace; font-size: 0.78rem; color: #a6e3a1;
          word-break: break-all; line-height: 1.6; }
.kv     { display: flex; gap: 12px; margin-bottom: 8px; font-size: 0.85rem; }
.kv .k  { color: #6c7086; min-width: 90px; }
.kv .v  { color: #cdd6f4; }
.badge-ok  { color: #a6e3a1; }
.badge-no  { color: #f38ba8; }
.flag-box  {
  background: #1e3a1e; border: 1px solid #a6e3a1;
  border-radius: 8px; padding: 18px 22px; margin-top: 10px;
  text-align: center; font-size: 1.1rem; color: #a6e3a1; letter-spacing: .05em;
}
a { color: #89b4fa; text-decoration: none; font-size: 0.82rem; }
a:hover { text-decoration: underline; }
.nav { display: flex; gap: 16px; margin-bottom: 30px; }
pre {
  background: #181825; border: 1px solid #313244;
  border-radius: 6px; padding: 16px; font-size: 0.78rem;
  overflow-x: auto; line-height: 1.6; color: #cdd6f4;
}
.comment { color: #6c7086; }
</style>
"""

LOGIN_PAGE = BASE_STYLE + """
<h1>AuthPortal</h1>
<p class="sub">Internal access only</p>
<div class="nav">
  <a href="/">Login</a>
  <a href="/hint">CBC Primer</a>
</div>
<div class="card">
  <h2>Sign In</h2>
  <form method="POST" action="/login">
    <label>Username <span style="color:#6c7086">(max 7 characters)</span></label>
    <input type="text" name="username" maxlength="7" placeholder="AAAAAAA" autocomplete="off" />
    <button type="submit">Login &rarr;</button>
  </form>
</div>
{% if error %}
<div class="card" style="border-color:#f38ba8">
  <span style="color:#f38ba8">{{ error }}</span>
</div>
{% endif %}
"""

DASHBOARD_PAGE = BASE_STYLE + """
<h1>AuthPortal</h1>
<p class="sub">Internal access only </p>
<div class="nav">
  <a href="/">Login</a>
  <a href="/hint">CBC Primer</a>
</div>

<div class="card">
  <h2>Your Profile</h2>
  <div class="kv"><span class="k">username</span>
    <span class="v">{{ profile.get('username', '???') }}</span></div>
  <div class="kv"><span class="k">isadmin</span>
    <span class="v {% if profile.get('isadmin') == '1' %}badge-ok{% else %}badge-no{% endif %}">
      {{ profile.get('isadmin', '?') }}
      {% if profile.get('isadmin') == '1' %}&nbsp;&#10003; ADMIN{% else %}&nbsp;&#10007; not admin{% endif %}
    </span></div>
</div>

<div class="card">
  <h2>Your Encrypted Cookie</h2>
  <p style="font-size:0.8rem;color:#6c7086;margin-bottom:10px;">
    This is your AES-CBC encrypted session. The server trusts whatever you send back.
  </p>
  <div class="mono">{{ cookie }}</div>
</div>

{% if profile.get('isadmin') == '1' %}
<div class="card">
  <h2>Admin Panel</h2>
  <div class="flag-box">{{ flag }}</div>
</div>
{% else %}
<div class="card" style="border-color:#45475a">
  <h2>Admin Panel</h2>
  <p style="color:#6c7086;font-size:0.85rem;">Access denied. Admins only.</p>
</div>
{% endif %}

"""

HINT_PAGE = BASE_STYLE + """
<h1>AuthPortal</h1>
<p class="sub">CBC Primer</p>
<div class="nav">
  <a href="/">Login</a>
  <a href="/hint">CBC Primer</a>
</div>
<div class="card">
  <h2>How CBC Decryption Works</h2>
  <pre>
Plaintext block N = Decrypt(Ciphertext[N])  XOR  Ciphertext[N-1]

For block 1:  P1 = Decrypt(C1) XOR IV
For block 2:  P2 = Decrypt(C2) XOR C1   &larr; C1 controls P2 !</pre>
</div>
<div class="card">
  <h2>The Malleability Property</h2>
  <p style="font-size:0.83rem;color:#a6adc8;line-height:1.8;">
    If you flip a bit in <strong>C1</strong>, the same bit flips in <strong>P2</strong>.<br>
    To change byte <em>j</em> of P2 from value <em>X</em> to value <em>Y</em>:<br>
  </p>
  <pre style="margin-top:10px;">
new_C1[j] = C1[j] XOR X XOR Y</pre>
</div>
<div class="card">
  <h2>Cookie Layout Reminder</h2>
  <pre>
base64_decode(cookie) = IV(16) + C1(16) + C2(16) + C3(16)
                                  ^
                                  Modify bytes here
                                  to control block 2 plaintext</pre>
</div>
"""

@app.route('/')
def index():
    return render_template_string(LOGIN_PAGE, error=None)


@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', '').strip()
    if not username:
        return render_template_string(LOGIN_PAGE, error='Username required.')
    if not username.isalnum():
        return render_template_string(LOGIN_PAGE, error='Alphanumeric only.')
    resp = make_response(redirect('/dashboard'))
    resp.set_cookie('profile', make_cookie(username), httponly=False)
    return resp


@app.route('/dashboard')
def dashboard():
    cookie  = request.cookies.get('profile', '')
    if not cookie:
        return redirect('/')
    profile = read_cookie(cookie)
    if not profile:
        return redirect('/')
    return render_template_string(
        DASHBOARD_PAGE,
        profile=profile,
        cookie=cookie,
        flag=FLAG
    )

@app.route('/hint')
def hint():
    return render_template_string(HINT_PAGE)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
