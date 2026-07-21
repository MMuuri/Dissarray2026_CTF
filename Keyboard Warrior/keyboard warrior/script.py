keyboard = "qwertyuiopåasdfghjklöäzxcvbnm"

msg = "disa{keyboard_layouts_are_crypto_too}"

cipher = ""

for c in msg:
    if c in keyboard:
        i = keyboard.index(c)
        cipher += keyboard[(i + 1) % len(keyboard)]
    else:
        cipher += c

print(cipher)

