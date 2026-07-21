# CBC Bit Flip — CTF Challenge

**Flag:** `DISA{cbc_b1t_flip_master}`
**Difficulty:** Medium
**Category:** Crypto
**Port:** `5000`

---

## Challenge Summary

A corporate auth portal encrypts your session using **AES-128-CBC**.
The encrypted cookie is shown to you on the dashboard.
The server decrypts and trusts whatever cookie you send back.

The cookie plaintext has a fixed structure:
```
Block 1  (bytes  0-15):  "username=AAAAAAA"
Block 2  (bytes 16-31):  ";isadmin=0;end=1"
Block 3  (bytes 32-47):  PKCS7 padding
```

The goal is to flip `isadmin=0` to `isadmin=1` without knowing the key.

---

## The Vulnerability
 
CBC decryption works like this:

```
P[1] = Decrypt(C[1]) XOR IV
P[2] = Decrypt(C[2]) XOR C[1]   ← C[1] directly controls P[2]
```

Flipping a bit in **C[1]** flips the same bit in **P[2]**.
This means you can modify plaintext block 2 by modifying ciphertext block 1.

---

## Intended Solution

### Step 1 — Log in

Visit `http://localhost:5000`, enter any username up to 7 characters.
You land on the dashboard with your encrypted cookie visible.

### Step 2 — Locate the target byte

```
Cookie raw bytes = IV(16) | C1(16) | C2(16) | C3(16)
                              ^
                              Modify C1 to control P2

P2 = ";isadmin=0;end=1"
              ^
              index 9 in P2 → index 16+9 = 25 in raw cookie bytes
```

### Step 3 — Craft the attack

```python
import base64

cookie = "<paste your cookie here>"

raw        = bytearray(base64.b64decode(cookie))
raw[25]   ^= ord('0') ^ ord('1')   # flip '0' → '1' at position 25
new_cookie = base64.b64encode(raw).decode()

print(new_cookie)
```

### Step 4 — Submit the modified cookie

In your browser, open DevTools → Application → Cookies.
Replace the `profile` cookie value with the output of the script above.
Refresh the page — the admin panel appears with the flag.

---

## Why Block 1 Gets Corrupted

Modifying `C1[9]` also corrupts `P1[9]` (the username becomes garbled).
This is expected — CBC modification always destroys the same block you modify.
The app uses `latin-1` decoding and only checks `isadmin`, so garbled
bytes in the username field don't matter.

---
