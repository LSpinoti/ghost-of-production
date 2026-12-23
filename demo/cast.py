"""Mr. Fezziwig and the Ghost, as SVG."""
INK="#22191a"
def fezziwig(mood):
    up=mood=="cheer"; hands=mood in("shock",)
    arm=lambda d:f'<path d="M{d} 0" />'
    if up: arms='<path d="M66 172Q30 140 34 96M194 172Q230 140 226 96" stroke="#7d2b27" stroke-width="25"/><circle cx="34" cy="88" r="14" fill="#f0c4a0"/><circle cx="226" cy="88" r="14" fill="#f0c4a0"/>'
    elif hands: arms='<path d="M66 178Q34 168 72 128M194 178Q226 168 188 128" stroke="#7d2b27" stroke-width="25"/>'
    elif mood=="wave": arms='<path d="M66 172Q36 200 56 236M194 172Q232 148 230 104" stroke="#7d2b27" stroke-width="25"/><circle cx="58" cy="240" r="14" fill="#f0c4a0"/><circle cx="230" cy="94" r="14" fill="#f0c4a0"/>'
    else: arms='<path d="M66 172Q36 200 56 236M194 172Q224 200 204 236" stroke="#7d2b27" stroke-width="25"/><circle cx="58" cy="240" r="14" fill="#f0c4a0"/><circle cx="202" cy="240" r="14" fill="#f0c4a0"/>'
    brow={"shock":"M94 74l22-8M166 74l-22-8","sad":"M94 82l22-10M166 82l-22-10","worry":"M94 80l22-7M166 80l-22-7"}.get(mood,"M95 76q11-9 22-2M143 74q11-7 22 2")
    mouth={"shock":'<ellipse cx="130" cy="129" rx="11" ry="14" fill="#5a2320"/>',"sad":f'<path d="M114 134q16-15 32 0" stroke="{INK}" stroke-width="5"/>',"worry":f'<path d="M115 130q8-7 15 0t15 0" stroke="{INK}" stroke-width="5"/>'}.get(mood,'<path d="M110 121q20 27 40 0z" fill="#5a2320"/>')
    r=6.5 if mood=="shock" else 5
    over='<circle cx="80" cy="122" r="14" fill="#f0c4a0"/><circle cx="180" cy="122" r="14" fill="#f0c4a0"/>' if hands else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="340" viewBox="0 0 260 340"><g fill="none" stroke-linecap="round" stroke-linejoin="round">
<ellipse cx="130" cy="328" rx="92" ry="10" fill="#5d7182" opacity=".55"/>
<path d="M104 272v44M156 272v44" stroke="#efe6d2" stroke-width="22"/><path d="M92 320h24M144 320h24" stroke="{INK}" stroke-width="16"/>
<path d="M62 176Q58 290 130 290T198 176Q180 142 130 142T62 176z" fill="#a33b32"/><path d="M104 146Q96 230 110 286Q130 292 150 286Q164 230 156 146z" fill="#1f4a38"/>
<g fill="#f0b455"><circle cx="130" cy="196" r="5"/><circle cx="130" cy="222" r="5"/><circle cx="130" cy="248" r="5"/></g>{arms}
<circle cx="130" cy="100" r="52" fill="#f0c4a0"/><g fill="#f6f3ea"><circle cx="78" cy="92" r="17"/><circle cx="182" cy="92" r="17"/><circle cx="76" cy="114" r="14"/><circle cx="184" cy="114" r="14"/></g>
<g fill="#e58f7b" opacity=".75"><circle cx="97" cy="116" r="10"/><circle cx="163" cy="116" r="10"/></g>
<path d="{brow}" stroke="#f6f3ea" stroke-width="8"/><g fill="{INK}"><circle cx="108" cy="96" r="{r}"/><circle cx="152" cy="96" r="{r}"/></g><g stroke="#e7c36a" stroke-width="4"><circle cx="108" cy="96" r="17"/><circle cx="152" cy="96" r="17"/><path d="M125 95q5-4 10 0"/></g>
<circle cx="130" cy="111" r="8" fill="#e59a80"/>{mouth}
<path d="M84 144q46 26 92 0l3 17q-49 27-98 0z" fill="#f0b455"/><path d="M160 158l14 46" stroke="#f0b455" stroke-width="18"/>
<path d="M72 60h116" stroke="{INK}" stroke-width="14"/><path d="M92 58V14Q130 4 168 14V58z" fill="{INK}"/><path d="M92 50h76" stroke="#a33b32" stroke-width="13"/>{over}</g></svg>'''
def ghost(mood="calm"):
    eyes='<path d="M92 118q9-12 18 0M134 118q9-12 18 0" stroke="#22303c" stroke-width="6" fill="none" stroke-linecap="round"/>' if mood=="happy" else '<ellipse cx="101" cy="114" rx="8" ry="11" fill="#22303c"/><ellipse cx="143" cy="114" rx="8" ry="11" fill="#22303c"/><circle cx="104" cy="110" r="3" fill="#fff"/><circle cx="146" cy="110" r="3" fill="#fff"/>'
    mouth='<path d="M108 134q14 16 28 0" stroke="#22303c" stroke-width="5" fill="none" stroke-linecap="round"/>' if mood=="happy" else '<ellipse cx="122" cy="138" rx="7" ry="5" fill="#22303c"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="0 0 300 300"><defs><linearGradient id="b" x2="0" y2="1"><stop stop-color="#f7fbfc"/><stop offset=".65" stop-color="#cfe2ea"/><stop offset="1" stop-color="#9fc0cf" stop-opacity=".15"/></linearGradient><radialGradient id="h"><stop stop-color="#cfe6f0" stop-opacity=".35"/><stop offset="1" stop-color="#cfe6f0" stop-opacity="0"/></radialGradient><radialGradient id="l"><stop stop-color="#ffd98a" stop-opacity=".9"/><stop offset="1" stop-color="#f0b455" stop-opacity="0"/></radialGradient></defs>
<circle cx="130" cy="150" r="129" fill="url(#h)"/><path d="M60 130Q60 56 122 56T184 130Q186 180 204 236Q184 262 164 238Q146 270 124 242Q102 270 84 240Q64 262 42 234Q58 180 60 130z" fill="url(#b)"/>
<g fill="#eaa79a" opacity=".6"><circle cx="86" cy="132" r="9"/><circle cx="158" cy="132" r="9"/></g>{eyes}{mouth}
<path d="M176 158Q206 170 228 152" stroke="#e6f0f4" stroke-width="20" stroke-linecap="round" fill="none"/><circle cx="240" cy="196" r="58" fill="url(#l)"/><path d="M232 154q8-12 16 0v14h-16z" fill="none" stroke="#4a3a22" stroke-width="5"/><rect x="224" y="168" width="32" height="42" rx="5" fill="#ffe3a0" stroke="#4a3a22" stroke-width="6"/><path d="M220 168h40M220 211h40" stroke="#4a3a22" stroke-width="7" stroke-linecap="round"/>
<path d="M66 84Q74 18 142 24Q190 30 204 70Q176 52 168 62L176 84Q120 58 66 84z" fill="#b8382f"/><path d="M62 88Q120 56 182 88" stroke="#fffaf0" stroke-width="19" stroke-linecap="round" fill="none"/><circle cx="206" cy="76" r="14" fill="#fffaf0"/></svg>'''
