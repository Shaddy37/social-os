import json
CLAUDE='<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path fill="#D97757" d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></svg>'
ANTH='<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" fill="#FFFFFF" fill-rule="evenodd"><path d="M13.827 3.52h3.603L24 20h-3.603l-6.57-16.48zm-7.258 0h3.767L16.906 20h-3.674l-1.343-3.461H5.017l-1.344 3.46H0L6.57 3.522zm4.132 9.959L8.453 7.687 6.205 13.48H10.7z"/></svg>'
XB='<svg viewBox="0 0 24 24" width="30" height="30"><rect width="24" height="24" rx="5" fill="#fff"/><path transform="translate(4.2 4.2) scale(0.65)" d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z" fill="#000"/></svg>'
CSS='''@font-face{font-family:I;src:url(file:///home/user/work/xc/Inter.ttf)}*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:#000;color:#fff;font-family:I;overflow:hidden}
.w{position:absolute;inset:0;padding:56px 64px 60px;display:flex;flex-direction:column}
.h{display:flex;align-items:center;gap:26px}.av{width:112px;height:112px;border-radius:50%;background:linear-gradient(135deg,#6D28D9,#C026D3,#EA580C);display:flex;align-items:center;justify-content:center;font:800 40px I;border:3px solid #2a2a2e}
.nm{display:flex;align-items:center;gap:12px;font:800 46px/1 I;letter-spacing:-.5px}.hd{font:500 33px I;color:#8B8B93;margin-top:10px}
.b{margin-top:48px;font:400 46px/1.25 I;letter-spacing:-.4px}.b p{margin-bottom:28px}.b b{font-weight:800}
.c{margin-top:auto;display:flex;gap:22px;height:440px}.l{flex:1;border-radius:26px;overflow:hidden;position:relative}.r{flex:1;border-radius:26px;background:#fff;color:#111;padding:30px 32px;position:relative;display:flex;flex-direction:column}
.src{margin-top:auto;text-align:right;font:500 22px I;color:#6b6b73}.k{font:700 22px I;color:#6b6b73;letter-spacing:1px}.t{font:900 38px/1.05 I;letter-spacing:-1px;margin-top:8px}'''
def card(slug,body,left,right):
    html=f'''<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="w"><div class="h"><div class="av" id="avatar">SS</div><div><div class="nm">Shadab Shams {XB}</div><div class="hd">@shadabshams</div></div></div>
<div class="b">{''.join('<p>'+p+'</p>' for p in body)}</div><div class="c"><div class="l">{left}</div><div class="r">{right}</div></div></div>'''
    open(f'{slug}.html','w').write(html)
tile=lambda bg,inner:f'<div style="position:absolute;inset:0;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px">{inner}</div>'
# 1 math
card('xc-claude-riemann',[
 '<b>JUST IN:</b> An Anthropic mathematician unveiled a <b>Claude-assisted proof of the Riemann hypothesis</b>.',
 'It had stumped the world\u2019s best mathematicians since <b>1859</b>. That\u2019s <b>167 years</b>.',
 'Days later, <b>OpenAI and Anthropic</b> published competing proofs on a cousin of <b>P vs NP</b>.',
 'Some top AI researchers now ask if future models should be <b>released at all</b>...'],
 tile('radial-gradient(circle at 50% 40%,#2b1a14,#111 70%)',f'<div style="width:190px">{CLAUDE}</div><div style="font:900 64px I;letter-spacing:-2px">1859 <span style="color:#D97757">\u2192</span> 2026</div>'),
 '<div class="k">MATH, SOLVED BY AI?</div><div class="t">Riemann hypothesis</div><div style="font:900 120px/1 I;letter-spacing:-5px;margin-top:22px">167<span style="font-size:44px;letter-spacing:-1px"> years</span></div><div style="font:600 26px I;color:#444;margin-top:6px">open, until a Claude-assisted proof</div><div style="margin-top:26px;border-top:2px dashed #ddd;padding-top:18px;display:flex;justify-content:space-between;font:700 26px I"><span>P vs NP</span><span style="color:#D97757">55 years open</span></div><div class="src">Source: Axios</div>')
# 2 ipo
bar=lambda n,v,w,c:f'<div style="margin-top:20px"><div style="display:flex;justify-content:space-between;font:800 28px I"><span>{n}</span><span>{v}</span></div><div style="height:30px;border-radius:8px;background:#f0eee9;margin-top:8px"><div style="height:100%;width:{w}%;border-radius:8px;background:{c}"></div></div></div>'
card('xc-anthropic-biggest-ipo',[
 '<b>BREAKING:</b> Anthropic is now the <b>biggest IPO in history</b>.',
 '<b>1,127,000,000 shares</b> at <b>$83</b>. About <b>$93.5B</b> raised, beating SpaceX\u2019s <b>$75B</b> record.',
 'All 7 co-founders are now worth about <b>$20B each</b> on paper.',
 'They pledged <b>80%</b> to charity. The filing calls it <b>\u201crevocable\u201d</b>...'],
 tile('#191919',f'<div style="width:230px">{ANTH}</div><div style="font:800 34px I;color:#bbb;letter-spacing:6px">ANTHROPIC</div>'),
 '<div class="k">LARGEST IPOs EVER</div><div class="t">Raised at listing</div>'+bar('Anthropic','$93.5B',100,'linear-gradient(90deg,#D97757,#EA580C)')+bar('SpaceX','$75B',80,'#9a9a9f')+'<div style="margin-top:22px;font:600 24px/1.3 I;color:#444">$83 a share, above the $70 to $78 range</div><div class="src">Source: SEC 8-K, TechCrunch</div>')
# 3 leak
rows=''.join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:13px 0;border-bottom:2px solid #f0eee9;font:700 26px I"><span style="text-decoration:line-through;color:#999">Provider {i}</span><span style="background:#FEE2E2;color:#B91C1C;border-radius:99px;padding:4px 14px;font:800 20px I">REMOVED</span></div>' for i in (1,2,3))
lock='<svg width="170" height="200" viewBox="0 0 170 200"><path d="M40 90 V60 a45 45 0 0 1 90 0 V90" fill="none" stroke="#fff" stroke-width="16"/><rect x="15" y="88" width="140" height="105" rx="20" fill="#fff"/><circle cx="85" cy="135" r="13" fill="#111"/><rect x="79" y="138" width="12" height="30" rx="5" fill="#111"/><path d="M128 40 L150 18" stroke="#EF4444" stroke-width="10" stroke-linecap="round"/></svg>'
card('xc-prompt-leak-canaries',[
 '<b>SECURITY:</b> A security firm sent nearly <b>2,000,000 AI prompts</b> hiding trackable secrets.',
 'It caught attackers <b>stealing data from 3 AI hosting providers</b>.',
 'OpenRouter dropped all 3 and pulled <b>125 endpoints</b> from its <b>Zero Data Retention</b> list.',
 'Your prompts are <b>not as private</b> as you think...'],
 tile('radial-gradient(circle at 50% 40%,#3a0d0d,#111 70%)',lock+'<div style="font:900 54px I;letter-spacing:-1.5px">2M canaries</div>'),
 '<div class="k">ZERO DATA RETENTION</div><div class="t">Provider list</div><div style="margin-top:12px">'+rows+'</div><div style="margin-top:16px;font:900 40px I;color:#B91C1C">\u2212125 endpoints</div><div class="src">Source: Dragos, OpenRouter</div>')
# 4 app
win=f'<div style="margin-top:16px;border:2px solid #e5e2dc;border-radius:16px;overflow:hidden;box-shadow:0 14px 30px rgba(0,0,0,.12)"><div style="background:#f4f2ee;padding:10px 14px;display:flex;gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:50%;background:#FF5F57"></i><i style="width:14px;height:14px;border-radius:50%;background:#FEBC2E"></i><i style="width:14px;height:14px;border-radius:50%;background:#28C840"></i><span style="margin-left:10px;font:700 20px I;color:#555">Habit Tracker</span></div><div style="padding:16px;display:grid;grid-template-columns:repeat(7,1fr);gap:8px">'+''.join(f'<i style="aspect-ratio:1;border-radius:6px;background:{"#D97757" if (k*7)%5<3 else "#efe9e2"}"></i>' for k in range(21))+'</div></div>'
card('xc-claude-desktop-apps',[
 '<b>NEW:</b> Claude can now turn <b>one prompt into a real desktop app</b>.',
 'Its own <b>icon</b>. Its own <b>window</b>. On Mac and Windows.',
 'It even works on <b>free accounts</b> (beta, needs Claude Desktop).',
 'The App Store just got <b>a lot more crowded</b>...'],
 tile('radial-gradient(circle at 50% 40%,#2b1a14,#111 70%)',f'<div style="width:150px;height:150px;border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(217,119,87,.35)"><div style="width:104px">{CLAUDE}</div></div><div style="font:800 40px I">Install as app</div>'),
 '<div class="k">CLAUDE ARTIFACTS BETA</div><div class="t">Prompt \u2192 app</div>'+win+'<div class="src">Source: Anthropic</div>')
print('ok')
