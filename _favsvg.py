import io
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">
<rect width="256" height="256" rx="48" fill="#38003c"/>
<circle cx="128" cy="128" r="84" fill="#ffffff"/>
<polygon fill="#1a1a2e" points="128,98 148,113 140,137 116,137 108,113"/>
<polygon fill="#1a1a2e" points="128,70 141,79 136,94 120,94 115,79"/>
<polygon fill="#1a1a2e" points="183,114 190,130 176,139 163,130 166,114"/>
<polygon fill="#1a1a2e" points="73,114 79,130 65,139 52,130 55,114"/>
<polygon fill="#1a1a2e" points="168,170 172,187 156,192 145,180 152,166"/>
<polygon fill="#1a1a2e" points="88,170 104,166 111,180 100,192 84,187"/>
</svg>
'''
io.open("favicon.svg","w",encoding="utf-8").write(svg)
print("ok")
