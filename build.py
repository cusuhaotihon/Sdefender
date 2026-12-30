import json
data=json.load(open('data.json'))
html=r'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,viewport-fit=cover">
<title>SDF</title>
<meta name="application-name" content="SDF"><meta name="apple-mobile-web-app-title" content="SDF">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#2563eb">
<meta property="og:title" content="SDF"><meta property="og:site_name" content="SDF"><meta property="og:description" content="Báo cáo công việc tuần VNPT S-Defender"><meta name="description" content="Báo cáo công việc tuần VNPT S-Defender">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<style>
:root{color-scheme:light;--bg:#eef2f7;--surface:#fff;--surface2:#f8fafc;--border:#e2e8f0;
--blue:#2563eb;--green:#16a34a;--yellow:#d97706;--red:#dc2626;--purple:#7c3aed;
--blue-g:rgba(37,99,235,.10);--green-g:rgba(22,163,74,.10);--yellow-g:rgba(217,119,6,.11);--red-g:rgba(220,38,38,.10);--purple-g:rgba(124,58,237,.10);
--text:#0f172a;--soft:#475569;--muted:#94a3b8;--r:.875rem;--rs:.5rem}
*{box-sizing:border-box;margin:0;padding:0}
html{font-size:16px;-webkit-text-size-adjust:100%}
html,body{max-width:100%;overflow-x:hidden;overscroll-behavior-x:none}@supports(overflow:clip){html,body{overflow-x:clip}}
@media(max-width:900px){body{touch-action:pan-y pinch-zoom}.tw{touch-action:pan-x pan-y}input,select,textarea{font-size:16px!important}.page,.card,.card-body{max-width:100%}canvas{max-width:100%}.card-title .hm{display:none}.card-head:has(.msel){flex-wrap:wrap;row-gap:.5rem}.card-head:has(.msel) .card-title{flex:1 1 calc(100% - 3rem);min-width:0}.card-head:has(.msel) .msel{order:3;flex:1 1 100%}}
@media (min-width:1280px){html{font-size:17px}}
@media (min-width:1600px){html{font-size:18px}}
@media (min-width:1900px){html{font-size:19px}}
body{font-family:"Be Vietnam Pro","Segoe UI",system-ui,-apple-system,sans-serif;font-size:.9rem;line-height:1.5;background:var(--bg);color:var(--text);min-height:100vh;padding:1.25rem 1rem 2rem}
.page{max-width:78rem;margin:0 auto;position:relative;z-index:1}
#bgfx{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none;display:none}
html.ok #bgfx.on{display:block}
@media(min-width:1500px){body{background-image:radial-gradient(600px 500px at 0% 20%,rgba(191,219,254,.55),transparent 70%),radial-gradient(520px 480px at 100% 35%,rgba(251,207,232,.45),transparent 70%),radial-gradient(560px 520px at 0% 85%,rgba(221,214,254,.5),transparent 70%),radial-gradient(520px 480px at 100% 90%,rgba(187,247,208,.45),transparent 70%);background-attachment:fixed}}
svg{flex:none}
/* topbar */
.topbar{display:flex;flex-direction:column;gap:.85rem;margin-bottom:1.1rem;padding:1rem 1.25rem .9rem;background:linear-gradient(120deg,#eef5ff 0%,#fff 55%);border:1px solid var(--border);border-radius:var(--r);position:relative;z-index:5}
.topbar::before{content:'';position:absolute;left:0;top:0;bottom:0;width:.28rem;border-radius:var(--r) 0 0 var(--r);background:linear-gradient(180deg,#3b82f6,#2563eb)}
.tb-top{display:flex;align-items:center;justify-content:space-between;gap:.8rem 1rem;flex-wrap:wrap}
.tb-act{display:flex;align-items:center;gap:.55rem}
.tb-meta{display:flex;align-items:center;justify-content:space-between;gap:.6rem 1rem;flex-wrap:wrap;padding-top:.8rem;border-top:1px dashed #d5e2f5}
.tb-pills{display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;min-width:0}
.tb-sync{display:inline-flex;align-items:center;gap:.45rem;font-size:.76rem;color:var(--muted);font-weight:500}.tb-sync .pulse{color:#22c55e}
.pill.pl-own svg{color:#2563eb}.pill.pl-week svg{color:#7c3aed}.pill.pl-dept svg{color:#0d9488}
.logo{box-shadow:0 4px 12px rgba(37,99,235,.18)}
.brand{display:flex;align-items:center;gap:.9rem;min-width:0}
.logo{width:3.1rem;height:3.1rem;border-radius:.8rem;background:#e2eeff;color:var(--blue);font-weight:800;font-size:1.05rem;letter-spacing:.02em;display:flex;align-items:center;justify-content:center}
.eyebrow{font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:.1rem}
.title{font-size:1.35rem;font-weight:800;letter-spacing:-.01em;line-height:1.2}
.tright{display:flex;align-items:center;gap:.55rem;flex-wrap:wrap}
.pill{display:inline-flex;align-items:center;gap:.45rem;padding:.38rem .85rem;border-radius:999px;font-size:.78rem;font-weight:500;background:#fff;box-shadow:0 1px 2px rgba(15,23,42,.04);color:var(--soft);border:1px solid var(--border)}
.pill b{color:var(--text);font-weight:600}
.pill svg{color:var(--muted)}
.status{display:inline-flex;align-items:center;gap:.45rem;padding:.4rem .9rem;border-radius:999px;font-size:.82rem;font-weight:700;border:1px solid}
.status.green{background:var(--green-g);color:var(--green);border-color:rgba(22,163,74,.3)}
.status.yellow{background:var(--yellow-g);color:var(--yellow);border-color:rgba(217,119,6,.3)}
.status.red{background:var(--red-g);color:var(--red);border-color:rgba(220,38,38,.3)}
.pulse{width:.5rem;height:.5rem;border-radius:50%;background:currentColor;animation:pulse 2s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
.pdfbtn{white-space:nowrap;display:inline-flex;align-items:center;gap:.45rem;background:var(--blue);color:#fff;border:0;border-radius:.6rem;padding:.5rem .95rem;font:inherit;font-size:.82rem;font-weight:600;cursor:pointer}
.dvt{width:100%;border-collapse:collapse;font-size:.84rem}.dvt th{font-size:.7rem;text-transform:uppercase;letter-spacing:.04em;color:#64748b;text-align:right;padding:.6rem .8rem;background:#f8fafc;border-bottom:1px solid var(--border);white-space:nowrap}.dvt th:first-child,.dvt td:first-child{text-align:left}.dvt td{text-align:right;padding:.55rem .8rem;border-bottom:1px solid #f1f5f9;font-variant-numeric:tabular-nums}.dvt td:first-child{font-weight:600;color:#0f172a}.dvt tr.tot td{font-weight:800;background:#f1f5f9;border-bottom:0}.dvt .up{color:#15803d;font-weight:700}.dvt .dn{color:#b91c1c;font-weight:700}.dvt .bar{display:inline-block;height:.4rem;border-radius:99px;background:#3b82f6;vertical-align:middle;margin-left:.4rem}
.dvt .bar{display:inline-block}@media(max-width:640px){.dvt:not(.knt) th:nth-child(2),.dvt:not(.knt) td:nth-child(2),.dvt:not(.knt) th:nth-child(3),.dvt:not(.knt) td:nth-child(3),.dvt:not(.knt) th:nth-child(8),.dvt:not(.knt) td:nth-child(8),.dvt .bar{display:none}.dvt{font-size:.76rem}.dvt th,.dvt td{padding:.5rem .45rem}.dvt th{font-size:.62rem;white-space:normal}.dvt td:first-child{font-size:.72rem;word-break:break-all}}
.k2{--a:#2563eb;--t:#eff6ff;--g1:#3b82f6;--g2:#2563eb;position:relative;display:grid;grid-template-columns:auto 1fr auto;grid-template-areas:"ic main side" "sub sub sub";align-items:center;gap:.15rem .8rem;padding:.8rem 1rem .7rem;border-radius:var(--r);border:1px solid var(--c20);background:linear-gradient(135deg,var(--t) 0%,#fff 75%);box-shadow:0 1px 2px rgba(15,23,42,.04);overflow:hidden;opacity:0;transform:translateY(10px);animation:k2in .55s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--d,0)*80ms);transition:transform .2s,box-shadow .2s}
.k2:hover{transform:translateY(-3px);box-shadow:0 10px 24px var(--c22)}
.k2::after{content:'';position:absolute;right:-1.6rem;top:-1.6rem;width:5.2rem;height:5.2rem;border-radius:50%;background:radial-gradient(circle,var(--c14),rgba(255,255,255,0) 70%);pointer-events:none}
.k2-ic{grid-area:ic;width:2.7rem;height:2.7rem;border-radius:.85rem;display:flex;align-items:center;justify-content:center;color:#fff;background:linear-gradient(135deg,var(--g1),var(--g2));box-shadow:0 4px 10px var(--c35)}
.k2-ic svg{width:1.35rem;height:1.35rem}
.k2-main{grid-area:main;min-width:0}
.k2-num{font-size:1.65rem;font-weight:800;line-height:1.1;letter-spacing:-.02em;color:var(--a);white-space:nowrap}.k2-num small{font-size:.9rem;font-weight:700;margin-left:.1rem}
.k2-label{font-size:.68rem;color:var(--soft);margin-top:.1rem;font-weight:700;text-transform:uppercase;letter-spacing:.05em}
.k2-side{grid-area:side;display:flex;align-items:center;justify-content:flex-end;position:relative;z-index:1}
.k2-sub{grid-area:sub;font-size:.74rem;color:var(--muted);margin-top:.35rem;padding-top:.4rem;border-top:1px dashed var(--c22)}
.k2 .chip{display:inline-flex;align-items:center;gap:.2rem;font-size:.76rem;font-weight:800;border-radius:999px;padding:.18rem .55rem}.k2 .chip.up{background:#dcfce7;color:#15803d}.k2 .chip.dn{background:#fee2e2;color:#b91c1c}.k2 .chip svg{width:.8rem;height:.8rem}
.spark path.ln{fill:none;stroke:var(--a);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:var(--len,200);stroke-dashoffset:var(--len,200);animation:k2draw 1.1s .3s ease forwards}.spark path.ar{fill:var(--c16);opacity:0;animation:k2fade .6s .9s ease forwards}.spark circle{fill:var(--a);opacity:0;animation:k2fade .3s 1.2s ease forwards}
.ring circle.bg{stroke:var(--c15)}.ring circle.fg{stroke:var(--a);transition:stroke-dashoffset 1.1s .25s cubic-bezier(.2,.8,.2,1)}
.ic-spin svg{animation:k2spin 3.2s linear infinite}.ic-wig svg{animation:k2wig 2.4s ease-in-out infinite}.ic-pop svg{animation:k2pop .6s .35s cubic-bezier(.3,1.6,.5,1) both}.ic-bob svg{animation:k2bob 2.2s ease-in-out infinite}
@keyframes k2in{to{opacity:1;transform:none}}@keyframes k2draw{to{stroke-dashoffset:0}}@keyframes k2fade{to{opacity:1}}@keyframes k2spin{to{transform:rotate(360deg)}}@keyframes k2pop{from{transform:scale(.2) rotate(-30deg)}to{transform:none}}@keyframes k2bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-2.5px)}}@keyframes k2wig{0%,86%,100%{transform:rotate(0)}90%{transform:rotate(-10deg)}94%{transform:rotate(9deg)}97%{transform:rotate(-5deg)}}
html.noanim .k2,html.noanim .k2 *{animation:none!important;transition:none!important;opacity:1!important;transform:none!important}html.noanim .spark path.ln{stroke-dashoffset:0!important}html.noanim .spark path.ar,html.noanim .spark circle{opacity:1!important}
@media(prefers-reduced-motion:reduce){.k2,.k2 *{animation:none!important;transition:none!important;opacity:1!important;transform:none!important}.spark path.ln{stroke-dashoffset:0}}
@media(max-width:640px){.k2{padding:.65rem .75rem .6rem;gap:.1rem .55rem}.k2-ic{width:2.3rem;height:2.3rem}.k2-num{font-size:1.3rem}.k2-label{font-size:.6rem}.k2-sub{font-size:.68rem}.k2-side .spark{display:none}.k2-side{align-self:start}}
.grp-label{font-weight:800;font-size:.95rem;color:#1e3a8a;margin:.15rem 0 .55rem;display:flex;gap:.6rem;align-items:baseline}.grp-label small{font-weight:500;font-size:.76rem;color:#64748b}
.toolbar{display:flex;justify-content:space-between;align-items:center;gap:.6rem;flex-wrap:wrap;margin:-.3rem 0 .9rem}.tabs{display:flex;gap:.55rem;flex-wrap:wrap;flex:1 1 30rem}.tabs a{flex:1 1 0;min-width:7.5rem;display:inline-flex;align-items:center;justify-content:center;gap:.5rem;font-size:.9rem;font-weight:700;color:#1e3a8a;background:#fff;border:1px solid #cfe0fb;border-radius:.8rem;padding:.65rem 1rem;text-decoration:none;box-shadow:0 2px 6px rgba(37,99,235,.10);transition:transform .15s,box-shadow .15s,background .15s,color .15s}.tabs a i{width:.6rem;height:.6rem;border-radius:50%;background:var(--tc,#2563eb);box-shadow:0 0 0 3px color-mix(in srgb,var(--tc,#2563eb) 18%,transparent)}.tabs a:hover{background:#2563eb;color:#fff;border-color:#2563eb;transform:translateY(-2px);box-shadow:0 6px 14px rgba(37,99,235,.25)}.tabs a:hover i{background:#fff;box-shadow:0 0 0 3px rgba(255,255,255,.3)}
.tbtns{display:flex;gap:.4rem}.tbtns button,.msel{font:inherit;font-size:.78rem;font-weight:600;color:#334155;background:#fff;border:1px solid var(--border);border-radius:.55rem;padding:.3rem .7rem;cursor:pointer}.tbtns button:hover,.msel:hover{background:#f1f5f9}
@media(max-width:700px){.toolbar{gap:.4rem;margin:-.4rem 0 .7rem}
.tabs{flex:1 1 100%;flex-wrap:nowrap;gap:.4rem;overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:none;touch-action:pan-x pan-y;padding:.15rem .1rem .3rem;margin:0 -.1rem;-webkit-mask-image:linear-gradient(90deg,#000 88%,transparent);mask-image:linear-gradient(90deg,#000 88%,transparent)}
.tabs::-webkit-scrollbar{display:none}
.tabs a{flex:0 0 auto;min-width:0;white-space:nowrap;font-size:.8rem;gap:.38rem;padding:.42rem .78rem;border-radius:99px;box-shadow:0 1px 3px rgba(37,99,235,.08)}
.tabs a:last-child{margin-right:1.2rem}
.tabs a i{width:.48rem;height:.48rem;box-shadow:0 0 0 2px color-mix(in srgb,var(--tc,#2563eb) 18%,transparent)}
.tabs a:hover{transform:none}
.tbtns{margin-left:auto;gap:.3rem}.tbtns button{font-size:.7rem;padding:.22rem .55rem;border-radius:99px;color:#64748b}
html .topbar .tb-pills{gap:.35rem}html .topbar .tb-meta{padding-top:.6rem;gap:.4rem}
html .topbar .pill{padding:.24rem .62rem;font-size:.72rem;gap:.3rem;border-width:1px!important}
html .topbar .pill svg{width:13px;height:13px}
html .topbar .status{padding:.24rem .62rem;font-size:.72rem;gap:.3rem}}
.cbtn{margin-left:auto;flex:none;width:1.7rem;height:1.7rem;display:inline-flex;align-items:center;justify-content:center;border:0;background:#f1f5f9;border-radius:.5rem;cursor:pointer;color:#475569}.cbtn:hover{background:#e2e8f0}.cbtn svg{transition:transform .2s}.card.collapsed .cbtn svg{transform:rotate(-90deg)}
.card.collapsed>.card-body{display:none}.card.collapsed>.card-head{border-bottom:0}
.xjbtn{flex:none;display:inline-flex;align-items:center;gap:.3rem;height:1.7rem;padding:0 .6rem;margin-left:.5rem;border:1px solid #c7d2fe;border-radius:.5rem;background:#eef2ff;color:#4338ca;font:700 .72rem/1 inherit;letter-spacing:.02em;cursor:pointer}.xjbtn:hover{background:#e0e7ff}.xjbtn:disabled{opacity:.6;cursor:wait}
@media(max-width:640px){.card-head:has(#dv-jpg) .card-title{padding-right:3.6rem}#dv-jpg{position:absolute;top:.55rem;right:2.8rem;margin:0}}
.dr-sech{display:flex;align-items:center;flex-wrap:wrap;gap:.5rem;padding:.7rem 1rem .5rem;font-weight:800;font-size:.86rem;color:#3730a3}.dr-sech small{font-weight:600;color:var(--muted);font-size:.74rem}.tbsec .dr-sech{color:#b45309}.tbsec{border-top-color:#fcd34d}.drt td.up{color:#15803d;font-weight:700}.drt td.dn{color:#b91c1c;font-weight:700}.dvt.drt.drt-it tr.tot td{background:#fff7e6!important;font-weight:800;color:#7c2d12}.dvt.drt.drt-it th{background:linear-gradient(180deg,#fffbeb,#fef3c7)!important;color:#92400e!important}.drt th.tbg{background:linear-gradient(180deg,#ecfdf5,#d1fae5)!important;color:#065f46!important}.drt td.tbc{color:#047857;background:#f7fdf9}.drt tr.tot td.tbc{background:#e7f8ef;font-weight:800}#dr-card .tw{overflow-x:auto}.drt.drt-cmp th:nth-child(n),.drt.drt-cmp td{white-space:nowrap}.drt th{vertical-align:middle}.drt thead tr:first-child th:nth-child(2){text-align:left}.drt thead tr+tr th:first-child{text-align:right}.drt th.grp{text-align:center!important;border-bottom:1px solid #c7d6f2}.drt thead tr:first-child th:first-child,.drt td:first-child{text-align:center!important;width:3.2rem;color:#64748b;font-weight:600}.drt thead tr+tr th{text-align:right!important;width:26%}.drt thead tr:first-child th:nth-child(2){width:22%}.drt thead tr:first-child th:nth-child(3){width:16%}.drt td:nth-child(2){text-align:left;font-weight:600;color:#0f172a;white-space:normal}.drt tr.tot td:first-child{color:#1e3a8a}.drt tr.cum td{background:#f5f3ff!important;color:#5b21b6;font-weight:700;border-top:1px solid #ddd6fe}.drt tr.cum td:nth-child(2){color:#5b21b6;font-size:.8rem}.drt tr.tot td:first-child{text-align:left!important;padding-left:1rem;width:auto;word-break:normal}.drt tr.cum td:first-child{text-align:left!important;color:#5b21b6;padding-left:1rem;font-size:.8rem}.drt tr.tot td:nth-child(n+2),.drt tr.cum td:nth-child(n+2){text-align:right!important;white-space:nowrap;font-size:inherit}.drt .ls{display:none}.drt .ls small{display:block;font-weight:500;font-size:.66rem;color:#7c3aed}.drt .free{margin-left:.35rem}#dr-card{scroll-margin-top:1rem}
@media(max-width:640px){.card-head:has(#dr-jpg) .card-title{padding-right:3.6rem}#dr-jpg{position:absolute;top:.55rem;right:2.8rem;margin:0}.dvt.drt th,.dvt.drt td{display:table-cell!important}.drt thead tr:first-child th:first-child,.drt td:first-child{width:1.6rem;padding-left:.3rem;padding-right:.3rem}.drt td:nth-child(2){font-size:.72rem}.drt .lf{display:none}.drt .ls{display:inline}.drt tr.cum td:first-child{font-size:.72rem;padding-left:.5rem}.drt tr.tot td:first-child{padding-left:.5rem}}
.rld{background:#fff!important;color:var(--blue)!important;border:1px solid #bfdbfe!important}.rld:hover{background:#eff6ff!important}.rld.spin svg{animation:rspin .8s linear infinite}@keyframes rspin{to{transform:rotate(360deg)}}.rtoast{position:fixed;left:50%;bottom:1.2rem;transform:translateX(-50%);background:#1e293b;color:#fff;padding:.55rem .95rem;border-radius:.7rem;font-size:.82rem;z-index:9999;box-shadow:0 6px 20px rgba(15,23,42,.25);opacity:0;transition:opacity .25s}.rtoast.on{opacity:1}
html{scroll-behavior:smooth}.rv-title{display:flex;align-items:baseline;gap:.7rem;flex-wrap:wrap;margin:.2rem 0 .7rem;font-weight:800;font-size:1.05rem;color:var(--headink,#1e3a8a)}.rv-title small{font-weight:500;font-size:.78rem;color:#64748b}.pdfbtn:hover{background:#1d4ed8}.pdfbtn:disabled{opacity:.6;cursor:wait}.jwrap{position:relative}.jmenu{position:absolute;right:0;top:calc(100% + .4rem);z-index:30;background:#fff;border:1px solid var(--border);border-radius:.8rem;box-shadow:0 12px 32px rgba(15,23,42,.16);padding:.35rem;min-width:17rem}.jmenu[hidden]{display:none}.jmenu button{display:block;width:100%;text-align:left;background:none;border:0;border-radius:.55rem;padding:.55rem .7rem;font:inherit;font-size:.86rem;font-weight:600;color:var(--text);cursor:pointer}.jmenu button:hover{background:#eef4ff}.jmenu small{display:block;font-weight:400;font-size:.74rem;color:var(--muted,#64748b);margin-top:.1rem}@media(max-width:640px){.jmenu{right:auto;left:0}}
/* kpi */
.tbw{overflow-x:auto;-webkit-overflow-scrolling:touch}.dvt.tbt th,.dvt.tbt td{display:table-cell!important;white-space:nowrap}#g-tb .rv-title span{background:linear-gradient(90deg,#059669,#7c3aed);-webkit-background-clip:text;background-clip:text;color:transparent}#tb-card{border-top:3px solid #10b981}#g-tb .seg{background:#ecfdf5;border-color:#a7f3d0}#g-tb .seg button{color:#047857}#g-tb .seg button.on{background:linear-gradient(180deg,#10b981,#047857);color:#fff;box-shadow:0 4px 12px -2px rgba(16,185,129,.45)}#g-tb .pk-sel{border-color:#a7f3d0}#g-tb .pk-sel span{color:#047857}.dvt.tbt{border-color:#a7f3d0}.dvt.tbt th{background:linear-gradient(180deg,#ecfdf5,#d1fae5)!important;color:#065f46!important;border-color:#a7f3d0!important}.dvt.tbt td{border-color:#e7f5ee}.dvt.tbt tbody tr:nth-child(even) td{background:#fbfefc}.dvt.tbt tr.tot td{font-weight:800;background:linear-gradient(180deg,#ede9fe,#e4dcfd)!important;color:#4c1d95;border-top:2px solid #a78bfa}.dvt.tbt tr.sub td:first-child{padding-left:1.4rem;color:#475569}.dvt.tbt tr.gh td{font-weight:700;background:#f0fdf4!important;color:#065f46}.dvt.tbt tr.cur td{background:#fef9c3!important}.tbt .bad{color:#dc2626;font-weight:700}.tbt .good{color:#059669;font-weight:700}.tb-foot{font-size:.72rem;color:var(--muted);margin-top:.6rem;line-height:1.45}#tb-kpis{margin-bottom:.9rem}
.kpi-row{display:grid;grid-template-columns:repeat(4,1fr);gap:.9rem;margin-bottom:1.1rem}
.kpi{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:1.1rem 1.25rem;position:relative;overflow:hidden}
.kpi::before{content:'';position:absolute;top:0;left:0;right:0;height:.2rem;background:var(--a)}
.kpi-ic{width:2.1rem;height:2.1rem;border-radius:.6rem;display:flex;align-items:center;justify-content:center;background:var(--ag);color:var(--a);margin-bottom:.7rem}
.kpi-num{font-size:2.2rem;font-weight:800;line-height:1;letter-spacing:-.02em;color:var(--a)}
.kpi-num small{font-size:1.1rem;font-weight:700;margin-left:.1rem}
.kpi-label{font-size:.72rem;color:var(--soft);margin-top:.35rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em}
.kpi-sub{font-size:.75rem;color:var(--muted);margin-top:.35rem}
/* cards */
.grid-main{display:grid;grid-template-columns:21rem 1fr;gap:.9rem;margin-bottom:.9rem}
.grid-2{align-items:start;display:grid;grid-template-columns:1fr 1fr;gap:.9rem;margin-bottom:.9rem}
.card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);overflow:hidden;min-width:0}
#g-rv .card:has(#rv-m){--cc:#2563eb;--cr:37,99,235}#g-rv .card:has(#rv-s){--cc:#7c3aed;--cr:124,58,237}#g-rv .card:has(#rv-t){--cc:#db2777;--cr:219,39,119}#g-rv .card:has(#rv-p){--cc:#0d9488;--cr:13,148,136}#g-rv .card:has(#rv-d){--cc:#ea580c;--cr:234,88,12}#g-rv .card:has(#rv-g){--cc:#16a34a;--cr:22,163,74}#g-rv .card:has(#dv-body){--cc:#4f46e5;--cr:79,70,229}
#g-rv .card{position:relative;border:1px solid rgba(var(--cr),.28);border-top:4px solid var(--cc);box-shadow:0 10px 26px -8px rgba(var(--cr),.28),0 2px 6px rgba(15,23,42,.04);transition:transform .2s,box-shadow .2s}
#g-rv .card:hover{transform:translateY(-3px);box-shadow:0 18px 36px -10px rgba(var(--cr),.38),0 2px 6px rgba(15,23,42,.05)}
#g-rv .card-head{background:linear-gradient(90deg,rgba(var(--cr),.12),rgba(var(--cr),.03) 60%,transparent);border-bottom:1px solid rgba(var(--cr),.18)}
#g-rv .card-title{color:var(--cc);font-weight:800}
#g-rv .card-title::before{content:'';flex:none;width:.7rem;height:.7rem;border-radius:.2rem;background:var(--cc);box-shadow:0 0 0 3px rgba(var(--cr),.2),0 3px 8px rgba(var(--cr),.45)}
#g-rv .card-body{background:linear-gradient(180deg,rgba(var(--cr),.035),transparent 45%)}
#g-rv .cbtn{color:var(--cc)}
@media(prefers-reduced-motion:reduce){#g-rv .card,#g-rv .card:hover{transition:none;transform:none}}
.card-head{display:flex;align-items:center;justify-content:space-between;gap:.6rem;padding:.85rem 1.15rem;border-bottom:1px solid var(--border)}
.card-title{display:flex;align-items:center;gap:.5rem;font-size:.74rem;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--soft)}
.card-title svg{color:var(--blue)}
.count{font-size:.72rem;font-weight:700;color:var(--soft);background:var(--surface2);border:1px solid var(--border);border-radius:999px;padding:.05rem .6rem}
.card-body{padding:1.1rem 1.15rem}
/* donut */
.donut-wrap{position:relative;width:11rem;height:11rem;margin:0 auto 1rem}
.donut-center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;pointer-events:none}
.donut-pct{font-size:1.9rem;font-weight:800;color:var(--blue);line-height:1.1}
.donut-label{font-size:.72rem;color:var(--muted)}
.legend-row{display:flex;justify-content:center;gap:.5rem 1.1rem;flex-wrap:wrap}
.legend-item{display:flex;align-items:center;gap:.4rem;font-size:.78rem;color:var(--soft)}
.dot{width:.65rem;height:.65rem;border-radius:50%;flex:none}
/* lists */
.task-list{display:flex;flex-direction:column;gap:.5rem}
.plan-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(24rem,1fr));gap:.5rem .75rem}
.task-row{display:flex;align-items:center;gap:.75rem;padding:.7rem .8rem;border-radius:var(--rs);background:var(--surface2)}
.task-check{width:1.7rem;height:1.7rem;border-radius:50%;background:var(--green-g);color:var(--green);display:flex;align-items:center;justify-content:center}
.task-info{flex:1;min-width:0}
.task-name{font-weight:600;font-size:.88rem;line-height:1.35}
.task-desc{font-size:.75rem;color:var(--muted);margin-top:.15rem;word-break:break-word}
.tag{flex:none;padding:.12rem .55rem;border-radius:.3rem;font-size:.72rem;font-weight:700;white-space:nowrap}
.tag-done{background:var(--green-g);color:var(--green)}
.empty{color:var(--muted);font-style:italic;font-size:.85rem;padding:.4rem 0}
.prog-list{display:flex;flex-direction:column;gap:1rem}
.prog-top{display:flex;justify-content:space-between;align-items:baseline;gap:.8rem;margin-bottom:.4rem;font-size:.86rem}
.prog-name{font-weight:600;line-height:1.35}
.prog-pct{font-weight:800;white-space:nowrap}
.prog-bar{height:.5rem;background:#e9edf3;border-radius:999px;overflow:hidden}
.prog-fill{height:100%;border-radius:999px;transition:width .6s cubic-bezier(.4,0,.2,1)}
.prog-meta{font-size:.74rem;color:var(--muted);margin-top:.35rem;word-break:break-word}
.chart-wrap{position:relative;height:15rem}
.dvt,.detail{border-collapse:separate;border-spacing:0;border:1px solid #dbe3ee;border-radius:.6rem;overflow:hidden}
.dvt th,.detail th{background:linear-gradient(180deg,#f1f6ff,#e6efff);color:#1e3a8a;font-weight:800;border-bottom:1px solid #c7d6f2;border-right:1px solid #d6e1f3;padding:.65rem .8rem}
.dvt td,.detail td{border-bottom:1px solid #e5eaf1;border-right:1px solid #eef2f7}
.dvt th:last-child,.dvt td:last-child,.detail th:last-child,.detail td:last-child{border-right:0}
.dvt tbody tr:nth-child(even) td,.detail tbody tr:nth-child(even) td{background:#f8fafc}
.dvt tbody tr:hover td,.detail tbody tr:hover td{background:#eef5ff}
.dvt tr.tot td{background:#e8f0fe!important;color:#1e3a8a;border-top:2px solid #93b4ea;border-bottom:0}
.detail tbody tr:last-child td{border-bottom:0}.detail td{vertical-align:middle}
.tw:has(.dvt),.tw:has(.detail){padding:.8rem}
@media(max-width:640px){.tw:has(.dvt){padding:.4rem}.dvt td{white-space:nowrap}.dvt td:first-child{white-space:normal}}
.mark{text-align:center;margin:1.2rem 0 .3rem;font-size:.78rem;color:#94a3b8;letter-spacing:.04em}.mark b{font-weight:800;color:#2563eb}.mark .copy{margin-top:.3rem;font-size:.7rem;letter-spacing:.02em;color:#a3adbd}
#g-rv .card:has(#rv-k){--cc:#0891b2;--cr:8,145,178}
.kn-grp{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:.6rem;margin-bottom:1rem}
.kg{position:relative;background:#fff;border:1px solid #e2e8f0;border-left:4px solid var(--g);border-radius:.75rem;padding:.6rem .75rem;box-shadow:0 4px 12px -6px rgba(15,23,42,.15);overflow:hidden}
.kg .n{display:flex;align-items:center;gap:.4rem;font-size:.72rem;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:.03em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kg .n i{flex:none;width:.55rem;height:.55rem;border-radius:50%;background:var(--g)}
.kg .v{font-size:1.25rem;font-weight:800;color:#0f172a;line-height:1.25;margin-top:.15rem}.kg .v small{font-size:.78rem;font-weight:700;color:var(--g);margin-left:.3rem}
.kg .d{font-size:.72rem;color:#64748b}.kg .b{height:.3rem;border-radius:9px;background:#f1f5f9;margin-top:.45rem;overflow:hidden}.kg .b span{display:block;height:100%;border-radius:9px;background:var(--g)}
.kn-grid{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.15fr);gap:1rem;align-items:start}
.kn-sub{font-size:.78rem;font-weight:700;color:#334155;margin:0 0 .5rem}
.knw{width:100%;overflow:hidden}.knt{width:100%;table-layout:fixed}.knt th,.knt td{text-align:right;white-space:nowrap;padding:.45rem .5rem!important;font-size:.8rem;overflow:hidden;text-overflow:ellipsis}.knt th{font-size:.66rem!important;white-space:normal!important;line-height:1.25;vertical-align:bottom;letter-spacing:.01em}.knt th:first-child,.knt td:first-child{width:4.6rem}.knt .sn{display:none}.knt td:first-child{white-space:nowrap!important}.knt th:first-child,.knt td:first-child{text-align:left}
.knt th .dt{display:inline-block;width:.5rem;height:.5rem;border-radius:50%;margin-right:.3rem;vertical-align:middle}
@media(max-width:1100px){.kn-grp{grid-template-columns:repeat(3,minmax(0,1fr))}.kn-grid{grid-template-columns:minmax(0,1fr)}}.kn-grid>div{min-width:0}
@media(max-width:640px){.kn-grp{grid-template-columns:repeat(2,minmax(0,1fr))}.kg:first-child{grid-column:1/-1}.kg .v{font-size:1.05rem}.knt th,.knt td{padding:.38rem .25rem!important;font-size:.7rem}.knt th{font-size:.58rem!important}.knt th .dt{display:block;margin:0 0 .2rem auto}.knt .ln{display:none}.knt .sn{display:inline}.knt th:first-child,.knt td:first-child{width:3.1rem}.knt tr.kpr td{font-size:.58rem;letter-spacing:-.02em;padding:.38rem .12rem!important;overflow:visible;text-overflow:clip}.knt tr.kpr td:first-child{font-size:.66rem}.knt th:nth-child(2),.knt td:nth-child(2),.knt:not(.pkt) th:last-child,.knt:not(.pkt) td:last-child{width:3.3rem}.knt td{font-size:.68rem}}

.knt{border:1px solid #99d5e3!important;box-shadow:0 8px 20px -10px rgba(8,145,178,.35)}
.knt th{background:linear-gradient(180deg,#0e7490,#0891b2)!important;color:#fff!important;border-right:1px solid rgba(255,255,255,.18)!important;border-bottom:3px solid var(--hc,#22d3ee)!important;font-weight:800;letter-spacing:.03em}
.knt th .dt{box-shadow:0 0 0 2px rgba(255,255,255,.85)}
.knt td{color:#0f172a;font-weight:600;font-variant-numeric:tabular-nums;border-right:1px solid #e0eef3!important;border-bottom:1px solid #e0eef3!important}
.knt td:first-child{font-weight:800;color:#0e7490;background:#f0fafc!important}
.knt td:last-child{font-weight:800;color:#0e7490;background:#ecfeff!important}
.knt tbody tr:nth-child(even) td:not(:first-child):not(:last-child){background:#f8fcfd}
.knt tbody tr:hover td{background:#cffafe!important}
.knt td.z{color:#cbd5e1;font-weight:500}
.knt tr.tot td{background:linear-gradient(180deg,#e0f7fb,#cdeff6)!important;color:#0e5566!important;border-top:2px solid #67c6dc!important;font-weight:800}
.knt tr.kpr td{background:#0e7490!important;color:#fff!important;border-top:0!important}
.knt td .sl{display:block;font-weight:800}.knt td .dv{display:block;font-size:.68rem;font-weight:700;color:#0891b2;margin-top:.1rem}.knt tr.tot td .dv{color:#0e7490}.knt tr.kpr td .dv{color:#a5f3fc}.knt tbody tr:hover td .dv{color:#0e7490}
@media(max-width:640px){.knt td .dv{font-size:.56rem;letter-spacing:-.03em}.knt tr.kpr td .dv{display:none}}@media(max-width:380px){.knt td .dv{font-size:.5rem}}
.pk-ctl{display:flex;gap:.4rem;margin-left:auto}#g-rv .card:has(#pk-body){--cc:#0f766e;--cr:15,118,110}
.pkt th:first-child,.pkt td:first-child{width:13.5rem;text-align:left}
.pkt th:last-child,.pkt td:last-child{width:11.5rem;text-align:left!important}
.pkt td:nth-last-child(2){font-weight:800;color:#0e7490;background:#ecfeff!important}
.pkt td:last-child{background:#fff!important;color:#334155!important;font-weight:600;font-size:.74rem}
.pkt td .p{display:block;font-size:.66rem;font-weight:600;color:#94a3b8;margin-top:.05rem}
.pkt td .pill{display:inline-block;max-width:100%;overflow:hidden;text-overflow:ellipsis;vertical-align:middle;border-radius:999px;padding:.12rem .5rem;font-weight:700;font-size:.7rem;color:#fff;background:var(--pc)}
.pkt td .pill+small{margin-left:.3rem;color:#64748b;font-weight:700}
.pkt td.pk-n{font-weight:800;color:#0e7490;background:#f0fafc!important;white-space:normal!important;word-break:break-all;font-size:.76rem}
@media(max-width:640px){.pkt th:last-child,.pkt td:last-child{display:none}.pkt td .p{display:none}.pkt th:first-child,.pkt td:first-child{width:4.7rem}.pkt td{font-size:.64rem!important;padding-left:.15rem!important;padding-right:.2rem!important}.pkt th:nth-child(2),.pkt td:nth-child(2),.pkt th:nth-last-child(2),.pkt td:nth-last-child(2){width:3.4rem}.pkt td.pk-n{font-size:.58rem!important}.pk-ctl{margin-left:0;width:100%}.pk-ctl .msel{flex:1}.card-head:has(.pk-ctl){flex-wrap:wrap}}
.kg{background:linear-gradient(135deg,rgba(var(--gr),.10) 0%,#fff 55%)!important;border-color:rgba(var(--gr),.28)!important;border-left-color:var(--g)!important;box-shadow:0 10px 24px -10px rgba(var(--gr),.45),0 2px 6px rgba(15,23,42,.04)!important;transition:transform .2s,box-shadow .2s}
.kg:hover{transform:translateY(-3px);box-shadow:0 16px 30px -10px rgba(var(--gr),.55),0 2px 6px rgba(15,23,42,.05)!important}
.kg .n{padding:5px 0 5px 5px;margin:-5px 0 -5px -5px}.kg .n i{box-shadow:0 0 0 3px rgba(var(--gr),.18),0 1px 3px rgba(var(--gr),.5)}
.kg .b{background:rgba(var(--gr),.12)}.kg .b span{box-shadow:0 0 8px rgba(var(--gr),.55)}
.pk-ctl{gap:.6rem;align-items:center;flex-wrap:wrap;justify-content:flex-end}.wk-sel select{min-width:13.5rem!important}.wk-sel{animation:wkIn .25s ease}@keyframes wkIn{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}.dv-ctl .pk-sel{border-color:#c7c2f5;box-shadow:0 2px 8px -2px rgba(79,70,229,.25)}.dv-ctl .pk-sel span{color:#4f46e5}
.seg{display:inline-flex;background:#e6f4f6;border:1px solid #b5e0e8;border-radius:.8rem;padding:.22rem;gap:.2rem}
.seg button{font:inherit;font-size:.88rem;font-weight:700;color:#0e7490;background:transparent;border:0;border-radius:.6rem;padding:.5rem 1.15rem;min-width:8.5rem;cursor:pointer;transition:background .15s,color .15s,box-shadow .15s;white-space:nowrap}
.seg button:hover{background:rgba(255,255,255,.7)}
.seg button.on{background:linear-gradient(180deg,#0891b2,#0e7490);color:#fff;box-shadow:0 4px 12px -2px rgba(8,145,178,.45)}
.pk-sel{display:inline-flex;align-items:center;gap:.5rem;background:#fff;border:1.5px solid #67c6dc;border-radius:.8rem;padding:.2rem .3rem .2rem .85rem;box-shadow:0 2px 8px -2px rgba(8,145,178,.25)}
.pk-sel span{font-size:.76rem;font-weight:800;color:#0e7490;text-transform:uppercase;letter-spacing:.04em}
.pk-sel select{font:inherit;font-size:.9rem;font-weight:700;color:#0f172a;background:transparent;border:0;outline:none;padding:.45rem .5rem;min-width:11.5rem;cursor:pointer}
@media(max-width:640px){.card-head:has(.pk-ctl){position:relative;padding-right:3.2rem}.card-head:has(.pk-ctl) .cbtn{position:absolute;top:.55rem;right:.75rem}.pk-ctl{flex-direction:column;align-items:stretch}.seg{width:100%}.seg button{flex:1;min-width:0;padding:.55rem .4rem}.pk-sel{width:100%}.pk-sel select{flex:1;min-width:0}}

.pkt{border-color:#c7c9f5!important;box-shadow:0 8px 20px -10px rgba(79,70,229,.35)!important}
.pkt th{background:linear-gradient(180deg,#4338ca,#6366f1)!important}
.pkt td{border-right-color:#ececfb!important;border-bottom-color:#ececfb!important}
.pkt td.pk-n{color:#3730a3!important;background:#f5f5ff!important}
.pkt td:nth-last-child(2){color:#3730a3!important;background:#eef0ff!important}
.pkt tbody tr:hover td{background:#e0e7ff!important}
.pkt tr.tot td{background:linear-gradient(180deg,#eef0ff,#e0e4ff)!important;color:#312e81!important;border-top:2px solid #a5b4fc!important}
.pkt tr.kpr td{background:#4338ca!important;color:#fff!important}
#g-rv .card:has(#pk-body){--cc:#4f46e5;--cr:79,70,229}
.seg:has(+.pk-sel){}.pk-card .seg{background:#eef0ff;border-color:#c7d2fe}.pk-card .seg button{color:#4338ca}.pk-card .seg button.on{color:#fff;background:linear-gradient(180deg,#6366f1,#4338ca);box-shadow:0 4px 12px -2px rgba(79,70,229,.45)}
.pk-card .pk-sel{border-color:#a5b4fc;box-shadow:0 2px 8px -2px rgba(79,70,229,.25)}.pk-card .pk-sel span{color:#4338ca}
.pkt td.hc{color:#0f172a;font-weight:700}.pkt td.hc.hi{font-weight:800}
.pkt td .p{color:#475569!important}
.pkt .mix{display:flex;height:.45rem;border-radius:9px;overflow:hidden;margin-top:.4rem;background:#eef2f7;gap:1px}.pkt .mix i{display:block;height:100%;min-width:2px}
.pk-legend{display:flex;flex-wrap:wrap;gap:.4rem 1rem;align-items:center;font-size:.74rem;color:#475569;margin:0 0 .6rem}.pk-legend b{color:#312e81}
.pk-legend .sw{display:inline-block;width:2.2rem;height:.55rem;border-radius:4px;background:linear-gradient(90deg,rgba(79,70,229,.04),rgba(79,70,229,.24));vertical-align:middle;margin:0 .3rem}

.knt thead th{vertical-align:bottom!important;text-align:center!important;height:3.6rem;padding:.45rem .35rem .6rem!important;line-height:1.2}
.knt thead th:first-child{text-align:left!important}
.knt th .dt{display:block!important;margin:0 auto .3rem!important;width:.62rem!important;height:.62rem!important}
.knt thead th .ln{display:block;white-space:normal}.knt thead th .sn{display:none}@media(max-width:640px){.knt thead th .ln{display:none}.knt thead th .sn{display:block}.knt thead th{height:3.2rem}}
.knt td{text-align:center!important}.knt td:first-child{text-align:left!important}
.knt td:last-child,.pkt td:nth-last-child(2){text-align:center!important}
.pkt td:last-child{text-align:left!important}
.knt thead th:last-child{text-align:center!important}
.pkt thead th:last-child{text-align:left!important}

/* warm theme for package table */
.pkt{border:1px solid #f6c9a4!important;box-shadow:0 10px 26px -12px rgba(234,122,58,.45),0 0 0 3px rgba(251,191,140,.12)!important}
.pkt thead th{background:linear-gradient(180deg,#fdebd9,#f9d6b6)!important;color:#7c2d12!important;border-right:1px solid rgba(255,255,255,.7)!important}
.pkt th .dt{box-shadow:0 0 0 2px #fff!important}.pkt thead th{border-bottom:3px solid var(--hc,#f6b98a)!important}
.pkt td{border-right-color:#f8eee5!important;border-bottom-color:#f8eee5!important}
.pkt td.pk-n{color:#9a3412!important;background:#fffaf5!important}
.pkt td:nth-last-child(2){color:#9a3412!important;background:#fff4ea!important}
.pkt tbody tr:hover td{background:#fff1e3!important}
.pkt tr.tot td{background:linear-gradient(180deg,#fff3e6,#ffe8d2)!important;color:#7c2d12!important;border-top:2px solid #f6b98a!important}
.pkt tr.kpr td{background:#f8cba6!important;color:#7c2d12!important}
#g-rv .card:has(#pk-body){--cc:#ea7a3a;--cr:234,122,58}
.pk-card .seg{background:#fff3e8;border-color:#f6cfae}.pk-card .seg button{color:#c2410c}.pk-card .seg button.on{color:#fff;background:linear-gradient(180deg,#f59e5b,#ea7a3a);box-shadow:0 4px 12px -2px rgba(234,122,58,.45)}
.pk-card .pk-sel{border-color:#f6c09a;box-shadow:0 2px 8px -2px rgba(234,122,58,.25)}.pk-card .pk-sel span{color:#c2410c}
.pk-legend b{color:#9a3412}.pk-legend .sw{background:linear-gradient(90deg,rgba(234,122,58,.05),rgba(234,122,58,.3))}

html.v-rv #prk,html.v-rv #g-pr,html.v-rv #g-dt,html.v-rv .t-pr,html.v-pr #rvk,html.v-pr #g-rv,html.v-pr #g-rp,html.v-pr .t-rv,html.v-rv #jmenu [data-g="g-pr"],html.v-rv #jmenu [data-g="g-dt"],html.v-pr #jmenu [data-g="g-rv"]{display:none!important}
#sdfStar{position:fixed;right:max(.6rem,env(safe-area-inset-right));top:50%;transform:translateY(-50%);z-index:90;display:flex;flex-direction:row;align-items:center;gap:.5rem;pointer-events:none}
html:not(.ok) #sdfStar{display:none}
#sdfStar>*{pointer-events:auto}
.st-btn{order:2;width:5.2rem;height:5.2rem;border:0;background:none;padding:0;cursor:pointer;filter:drop-shadow(0 8px 14px rgba(232,146,15,.38));animation:stBob 3.2s ease-in-out infinite;-webkit-tap-highlight-color:transparent}
.st-btn svg{width:100%;height:100%;overflow:visible;transition:transform .25s cubic-bezier(.34,1.56,.64,1)}
.st-btn:hover svg{transform:rotate(-8deg) scale(1.08)}
.st-btn.st-pop svg{animation:stPop .45s cubic-bezier(.34,1.56,.64,1)}
.st-eyes{transform-box:fill-box;transform-origin:center;animation:stBlink 4.2s infinite}
@keyframes stBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes stBlink{0%,90%,100%{transform:scaleY(1)}93%{transform:scaleY(.1)}96%{transform:scaleY(1)}97.5%{transform:scaleY(.15)}99%{transform:scaleY(1)}}
@keyframes stPop{0%{transform:scale(1)}35%{transform:scale(.82,1.12)}70%{transform:scale(1.12,.9)}100%{transform:scale(1)}}
.st-tip{position:absolute;right:calc(100% + .5rem);top:50%;margin-top:-1.4rem;width:13rem;max-width:13rem;background:#fff;color:#7c2d12;font-size:.8rem;font-weight:700;border:1.5px solid #fcd34d;border-radius:1rem 1rem .3rem 1rem;padding:.55rem .8rem;text-align:left;box-shadow:0 10px 24px -8px rgba(245,158,11,.45);opacity:0;transform:translateX(6px);transition:opacity .3s,transform .3s;pointer-events:none!important}
.st-tip.on{opacity:1;transform:none}
.st-menu{position:absolute;right:calc(100% + .5rem);top:50%;margin-top:-8.5rem;width:17.5rem;background:#fff;border:1px solid #fde4b0;border-radius:1.1rem;padding:.55rem;box-shadow:0 22px 48px -14px rgba(15,23,42,.35),0 0 0 4px rgba(253,230,138,.25);opacity:0;transform:translateX(10px) scale(.96);transform-origin:right center;visibility:hidden;transition:opacity .2s,transform .2s,visibility .2s}
.st-menu.on{opacity:1;transform:none;visibility:visible}
.st-h{font-size:.7rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#b45309;padding:.25rem .5rem .45rem}
.st-menu button{display:flex;align-items:center;gap:.7rem;width:100%;text-align:left;font:inherit;background:transparent;border:1.5px solid transparent;border-radius:.8rem;padding:.55rem .6rem;cursor:pointer;color:#0f172a;transition:background .15s,border-color .15s}
.st-menu button:hover{background:#fffbeb}
.st-menu button.on{background:#fff7e0;border-color:#fcd34d}
.st-menu button.on b::after{content:' ✓';color:#d97706}
.st-ic{flex:none;width:2.3rem;height:2.3rem;border-radius:.7rem;display:grid;place-items:center;font-size:1.15rem}
.st-menu b{display:block;font-size:.88rem;font-weight:800}.st-menu small{display:block;font-size:.72rem;color:#64748b;margin-top:.1rem}
@media(max-width:640px){.st-btn{width:4.4rem;height:4.4rem}.st-menu{width:min(17.5rem,calc(100vw - 6.5rem))}}
@media(prefers-reduced-motion:reduce){.st-btn,.st-eyes{animation:none}}

.topbar{background:linear-gradient(120deg,#eaf2ff 0%,#f5f0ff 45%,#fff7fb 100%)!important;border:1.5px solid #d6e3fb!important;box-shadow:0 14px 34px -18px rgba(37,99,235,.35)}
.tb-bg{position:absolute;inset:0;border-radius:inherit;overflow:hidden;pointer-events:none;z-index:0}
.tb-bg svg{position:absolute;right:-1rem;top:0;height:100%;width:46%;max-width:36rem;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 30%);mask-image:linear-gradient(90deg,transparent 0,#000 30%)}
.topbar>*:not(.tb-bg){position:relative;z-index:1}.topbar>.tb-top{z-index:5}
.topbar .chibi-logo{position:relative;width:4.1rem;height:4.1rem;border-radius:1.2rem;background:linear-gradient(160deg,#ffffff,#e3edff);box-shadow:0 8px 18px -6px rgba(37,99,235,.45),inset 0 0 0 2px #fff;padding:.35rem;animation:chBob 3.4s ease-in-out infinite}
.topbar .chibi-logo svg{width:100%;height:100%;overflow:visible}
.ch-eyes{transform-box:fill-box;transform-origin:center;animation:stBlink 3.8s infinite}
.ch-tag{position:absolute;bottom:-.45rem;left:50%;transform:translateX(-50%);font-size:.58rem;font-weight:900;letter-spacing:.06em;color:#fff;background:linear-gradient(180deg,#3b82f6,#1d4ed8);border:2px solid #fff;border-radius:999px;padding:.05rem .45rem;box-shadow:0 3px 8px rgba(29,78,216,.35)}
@keyframes chBob{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-3px) rotate(-3deg)}}
.topbar .eyebrow span{display:inline-block;font-size:.66rem;font-weight:800;letter-spacing:.08em;color:#6d28d9;background:rgba(237,233,254,.9);border:1px solid #ddd6fe;border-radius:999px;padding:.18rem .65rem;margin-bottom:.35rem}
.topbar .title{font-size:1.75rem;font-weight:900;color:#1e40af;letter-spacing:-.015em;text-shadow:0 2px 0 #fff,0 6px 16px rgba(59,130,246,.25)}
.ti-sp{display:inline-block;font-size:1.1rem;vertical-align:super;animation:spk 2.2s ease-in-out infinite}
@keyframes spk{0%,100%{transform:scale(1) rotate(0);opacity:1}50%{transform:scale(1.25) rotate(15deg);opacity:.7}}
.topbar .brand{gap:1.05rem}
.topbar .pill{border-width:1.5px!important;border-radius:999px;font-weight:700;padding:.42rem .95rem;backdrop-filter:blur(4px)}
.topbar .pill.pl-own{background:#eef5ff;border-color:#c7dbff;color:#1e3a8a}
.topbar .pill.pl-week{background:#f4efff;border-color:#ddd2fe;color:#4c1d95}
.topbar .pill.pl-dept{background:#ebfaf6;border-color:#bfeee2;color:#115e59}
.topbar .tb-meta{border-top:1.5px dashed #cbdcf7}
@media(max-width:640px){.topbar .eyebrow span{font-size:.56rem;letter-spacing:.03em;padding:.15rem .5rem}.tb-bg svg{width:85%;opacity:.55}.topbar .title{font-size:1.4rem}.topbar .chibi-logo{width:3.5rem;height:3.5rem}}
@media(prefers-reduced-motion:reduce){.topbar .chibi-logo,.ch-eyes,.ti-sp{animation:none}}
.gq{font-size:.98rem;font-weight:800;color:#1e3a8a;margin:0 0 .75rem;text-align:left}
.gopts{display:flex;flex-direction:column;gap:.55rem}
.gopts button{display:flex!important;align-items:center;gap:.75rem;width:100%;margin:0!important;text-align:left;font:inherit;font-size:.95rem!important;font-weight:700!important;color:#0f172a!important;background:#f8fafc!important;border:1.5px solid #e2e8f0!important;border-radius:.8rem!important;padding:.65rem .8rem!important;box-shadow:none!important;cursor:pointer;transition:background .15s,border-color .15s,transform .15s}
.gopts button b{flex:none;width:1.9rem;height:1.9rem;border-radius:.55rem;display:grid;place-items:center;background:#e0e7ff;color:#3730a3;font-weight:900}
.gopts button:hover{background:#eef4ff!important;border-color:#93c5fd!important;transform:translateX(2px)}
.gopts button.good{background:#ecfdf5!important;border-color:#34d399!important}.gopts button.good b{background:#10b981;color:#fff}
.gopts button.bad{background:#fef2f2!important;border-color:#fca5a5!important}.gopts button.bad b{background:#ef4444;color:#fff}
.free{display:inline-block;font-size:.62rem;font-weight:800;color:#047857;background:#d1fae5;border:1px solid #a7f3d0;border-radius:999px;padding:.05rem .45rem;margin-left:.35rem;vertical-align:middle;letter-spacing:.02em}

#g-rv .card:has(#pv-body){--cc:#4f46e5;--cr:79,70,229}
.pvt{border-color:#c7cdfb!important;box-shadow:0 10px 26px -12px rgba(79,70,229,.4)!important}
.pvt thead th{background:linear-gradient(180deg,#eef0ff,#dde2ff)!important;color:#3730a3!important;border-right:1px solid rgba(255,255,255,.7)!important;border-bottom:3px solid var(--hc,#a5b4fc)!important}
.pvt td{border-right-color:#eef0fb!important;border-bottom-color:#eef0fb!important}
.pvt td.pv-n{text-align:left!important;font-weight:800;color:#3730a3;background:#f6f7ff!important;white-space:nowrap}
.pvt td.pv-n small{display:block;font-weight:600;color:#64748b;font-size:.68rem}
.pvt td.pv-r{width:3rem;font-weight:800;color:#4f46e5;background:#f6f7ff!important}
.pvt td:nth-last-child(2){font-weight:800;color:#3730a3;background:#f1f3ff!important}
.pvt td.pv-s{text-align:left!important}.pvt td.pv-s .bar2{display:inline-block;height:.45rem;border-radius:9px;background:linear-gradient(90deg,#a5b4fc,#4f46e5);vertical-align:middle;margin-left:.4rem}
.pvt tbody tr:hover td{background:#e8ebff!important}.pvt td.pv-n .sn,.pvt tr.tot .sn{display:none}.pvt td:last-child{background:#fff!important;color:#3730a3!important}.pv-card .pk-legend b{color:#4338ca}
.pvt tr.tot td,.pvt tfoot td{background:linear-gradient(180deg,#f1f3ff,#e0e5ff)!important;color:#3730a3!important;border-top:2px solid #b4bdf8!important}
.pvt th:first-child,.pvt td:first-child{width:3rem}.pvt th:nth-child(2),.pvt td:nth-child(2){width:11rem}.pvt th:last-child,.pvt td:last-child{width:11rem}
.pvw{max-height:24rem;overflow-x:hidden!important;overflow-y:auto!important;overscroll-behavior:none;border-radius:12px;scrollbar-width:thin;scrollbar-color:#a5b4fc #eef2ff}
.pvw::-webkit-scrollbar{width:8px}.pvw::-webkit-scrollbar-track{background:#eef2ff;border-radius:9px}.pvw::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#c7d2fe,#818cf8);border-radius:9px}
.pvw .pvt{border-collapse:separate!important;border-spacing:0;overflow:visible!important}.pvw .pvt thead th{position:-webkit-sticky;position:sticky;top:0;z-index:2}.pvw .pvt tfoot td{position:-webkit-sticky;position:sticky;bottom:0;z-index:2}
.pv-hint{text-align:center;font-size:.72rem;font-weight:600;color:#4f46e5;margin-top:.45rem;opacity:.85}
.eqh{align-items:stretch!important}.eqh>.card.collapsed{align-self:start}.eqh>.card:not(.collapsed){display:flex;flex-direction:column}.eqh>.card:not(.collapsed)>.card-body{flex:1;display:flex;flex-direction:column;justify-content:center}
.pkt tr.pk-sep td{background:#fff7ed!important;color:#c2410c!important;text-align:left!important}.pkt tr.pk-sep td:first-child{width:auto!important}
@media(max-width:640px){.pkt .free{font-size:.5rem;padding:0 .3rem;margin-left:.15rem}.pkt td.pk-n{line-height:1.25}.pkt .mix{margin-top:.25rem}
#sdfStar{right:-.35rem;transform:translateY(-50%) scale(.72);transform-origin:right center;opacity:.92}}
html.noanim .pkw{max-height:none!important;overflow:visible!important}html.noanim .pk-hint{display:none}
.pkw{overflow-x:hidden!important;overflow-y:auto!important;overscroll-behavior:none;border-radius:12px;scrollbar-width:thin;scrollbar-color:#fdba74 #fff7ed}
.pkw::-webkit-scrollbar{width:8px}.pkw::-webkit-scrollbar-track{background:#fff7ed;border-radius:9px}.pkw::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#fed7aa,#fb923c);border-radius:9px}
.pkw .pkt{border-collapse:separate!important;border-spacing:0;overflow:visible!important}.pkw .pkt thead th{position:-webkit-sticky;position:sticky;top:0;z-index:3}.pkw .pkt tfoot tr:last-child td{position:-webkit-sticky;position:sticky;bottom:0;z-index:3}.pkw .pkt tfoot tr:first-child td{position:-webkit-sticky;position:sticky;bottom:var(--pkf2,0px);z-index:3}
.pkt tr.pk-sep td{background:#fff7ed!important;color:#c2410c;font-size:.72rem;font-weight:800;letter-spacing:.04em;text-transform:uppercase;text-align:left!important;padding:.4rem .7rem!important}
.pk-hint{color:#c2410c}
html.noanim .pvw{max-height:none!important;overflow:visible!important}html.noanim .pv-hint{display:none}
.pv-card .pk-sel{border-color:#b4bdf8}.pv-card .pk-sel span{color:#4338ca}
@media(max-width:640px){.pvt th,.pvt td{padding-left:.12rem!important;padding-right:.12rem!important}.pvt thead th{font-size:.52rem!important}.pvt th:nth-child(3),.pvt td:nth-child(3){width:3.1rem}.pvt th:nth-child(2),.pvt td:nth-child(2){width:2.4rem}.pvt td.pv-n small,.pvt td.pv-n .ln{display:none}.pvt td.pv-n .sn,.pvt tr.tot .sn{display:inline}.pvt tr.tot .ln{display:none}.pvt th:nth-last-child(2),.pvt td:nth-last-child(2){width:3.2rem}.pvt td.pv-r{font-size:.6rem!important}.pvt th:last-child,.pvt td:last-child{display:none}.pvt th:first-child,.pvt td:first-child{width:1.35rem}.pvt td{font-size:.64rem!important}.pvt th:nth-child(2),.pvt td:nth-child(2){width:2.15rem}.pvt th:first-child,.pvt td:first-child{width:1.15rem}.pvt th:nth-child(3),.pvt td:nth-child(3){width:2.45rem!important}.pvw .pvt th:nth-last-child(2),.pvw .pvt td:nth-last-child(2){width:2.7rem}.pvt th:nth-child(2),.pvt td:nth-child(2){width:2rem}.pvt th,.pvt td{padding-left:.07rem!important;padding-right:.07rem!important}.pvt th:nth-child(7),.pvt td:nth-child(7),.pvt th:nth-child(8),.pvt td:nth-child(8){width:1.45rem}.pvt td{font-size:.6rem!important}.pvw .pvt tfoot td{font-size:.56rem!important;letter-spacing:-.03em;text-overflow:clip!important}.pvt thead th{text-overflow:clip!important}}
.stack{display:flex;flex-direction:column;gap:.9rem;min-width:0}
/* table */
.tw{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:.84rem}
th{text-align:left;padding:.5rem .7rem;font-size:.66rem;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);border-bottom:1px solid var(--border);white-space:nowrap}
td{padding:.65rem .7rem;border-bottom:1px solid rgba(0,0,0,.05);vertical-align:top;color:var(--soft)}
tr:last-child td{border-bottom:0}
td.n{color:var(--text);font-weight:600}
.risk-table{min-width:0}
.sev{display:inline-block;padding:.12rem .55rem;border-radius:.3rem;font-size:.72rem;font-weight:700;white-space:nowrap}
.s-red{background:var(--red-g);color:var(--red)}.s-yel{background:var(--yellow-g);color:var(--yellow)}.s-blue{background:var(--blue-g);color:var(--blue)}.s-green{background:var(--green-g);color:var(--green)}.s-gray{background:#eef1f6;color:var(--soft)}
.detail{min-width:56rem}
.bar-mini{display:flex;align-items:center;gap:.5rem;min-width:7rem}.bar-mini .prog-bar{flex:1;height:.4rem}.bar-mini span{font-size:.78rem;font-weight:700;color:var(--text);min-width:2.2rem;text-align:right}
/* plan */
.plan-row{display:flex;align-items:flex-start;gap:.75rem;padding:.7rem .8rem;border-radius:var(--rs);background:var(--surface2)}
.p-dot{width:.65rem;height:.65rem;border-radius:50%;margin-top:.35rem;flex:none}
.p-h{background:var(--red)}.p-m{background:var(--yellow)}.p-l{background:var(--blue)}
.plan-text{font-size:.88rem;font-weight:600;line-height:1.35}.plan-sub{font-size:.75rem;color:var(--muted);margin-top:.15rem}
.plan-leg{display:flex;gap:1rem;flex-wrap:wrap;margin-top:.8rem;padding-top:.8rem;border-top:1px solid var(--border);font-size:.74rem;color:var(--muted)}
.plan-leg span{display:flex;align-items:center;gap:.35rem}.plan-leg .p-dot{margin:0}
/* footer */
.footer-bar{display:grid;grid-template-columns:repeat(4,1fr);background:var(--surface);border:1px solid var(--border);border-radius:var(--r);overflow:hidden;margin-bottom:.9rem}
.fc{padding:1rem 1.2rem;text-align:center;border-right:1px solid var(--border)}.fc:last-child{border-right:0}
.fc-num{font-size:1.7rem;font-weight:800;line-height:1.2}.fc-label{font-size:.7rem;color:var(--muted);margin-top:.15rem;text-transform:uppercase;letter-spacing:.06em}
.note{text-align:right;font-size:.74rem;color:var(--muted);padding:.2rem .25rem 0}
/* popup */
.ov{position:fixed;inset:0;background:rgba(15,23,42,.38);display:flex;align-items:flex-start;justify-content:center;padding:4.5rem 1rem;z-index:20}
.pop{background:#fff;border:1px solid var(--border);border-radius:var(--r);box-shadow:0 12px 40px rgba(0,0,0,.2);max-width:29rem;width:100%;padding:1.25rem 1.4rem;border-top:.25rem solid var(--blue)}
.pop h3{font-size:1.05rem}.pop p{margin:.15rem 0 .7rem;color:var(--muted);font-size:.78rem}.pop ul{margin:0 0 .9rem;padding-left:1.1rem;font-size:.84rem;max-height:45vh;overflow:auto}.pop li{margin:.3rem 0}
.pop button.ghost{background:#eef2f7;color:var(--soft)}
.pop button{background:var(--blue);color:#fff;border:0;border-radius:.5rem;padding:.45rem 1rem;cursor:pointer;font:inherit;font-size:.84rem}
.tgbtn{background:var(--surface2);border:1px solid var(--border);color:var(--soft);border-radius:.5rem;padding:.25rem .8rem;font:inherit;font-size:.78rem;font-weight:600;cursor:pointer}.tgbtn:hover{background:#eef2f7}
.dcards{display:none}
.dc{padding:.85rem .95rem;border-top:1px solid var(--border)}.dc:first-child{border-top:0}
.dc-top{display:flex;gap:.6rem;align-items:flex-start;justify-content:space-between}
.dc-name{font-weight:700;font-size:.92rem;line-height:1.35}.dc-name i{font-style:normal;color:var(--muted);font-weight:600;margin-right:.35rem}
.dc-meta{font-size:.78rem;color:var(--soft);margin:.35rem 0 .5rem;display:flex;flex-wrap:wrap;gap:.2rem .8rem}
.dc-out{font-size:.78rem;color:var(--muted);margin-top:.45rem;word-break:break-word}
/* responsive */
@media (max-width:960px){.kpi-row{grid-template-columns:repeat(2,1fr)}.grid-main,.grid-2{grid-template-columns:1fr}.footer-bar{grid-template-columns:repeat(2,1fr)}.fc:nth-child(2){border-right:0}.fc:nth-child(-n+2){border-bottom:1px solid var(--border)}}
@media (max-width:640px){.detail,.tw:has(.detail){display:none}.dcards{display:block}.plan-list{grid-template-columns:1fr}body{padding:.75rem .6rem 1.5rem}.topbar{padding:.85rem .9rem}.title{font-size:1.15rem}.logo{width:2.6rem;height:2.6rem}
.tb-act{width:100%;gap:.45rem}.tb-act .pdfbtn{padding:.5rem .6rem}.tb-act .jwrap,.tb-act #pdf{flex:1}.tb-act .pdfbtn{width:100%;justify-content:center}.tb-sync{width:100%}.kpi{padding:.9rem 1rem}.kpi-num{font-size:1.8rem}.card-body{padding:.9rem}.card-head{padding:.75rem .9rem}.chart-wrap{height:13rem}.donut-wrap{width:10rem;height:10rem}}
/* print */
.print-img{display:none}
@media print{
@page{size:A4;margin:10mm}
html{font-size:12.5px!important}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{background:#fff;padding:0}.page{max-width:none}
.pdfbtn,.ov,.jwrap{display:none!important}
.donut-wrap canvas,.chart-wrap canvas{display:none!important}
.print-img{display:block!important;width:100%;height:100%;object-fit:contain}
.kpi-row{grid-template-columns:repeat(4,1fr)!important}
.grid-main{grid-template-columns:16rem 1fr!important}
.grid-2{align-items:start;grid-template-columns:1fr!important}.stack{display:grid!important;grid-template-columns:1fr 1fr!important;gap:.9rem!important}.stack .card{margin:0!important}
.card-head{break-after:avoid}.detail{font-size:.88rem;table-layout:fixed!important;width:100%!important}.detail th,.detail td{overflow-wrap:anywhere;word-break:break-word;padding:.4rem .35rem!important}.detail th:nth-child(1){width:6%}.detail th:nth-child(2){width:22%}.detail th:nth-child(3){width:11%}.detail th:nth-child(4){width:10%}.detail th:nth-child(5){width:10%}.detail th:nth-child(6){width:10%}.detail th:nth-child(7){width:10%}.detail th:nth-child(8){width:21%}.stack .chart-wrap{height:15rem!important}.detail .bar-mini{min-width:0!important}.detail .bar-mini .prog-bar{display:none}.detail .bar-mini span{text-align:left;font-size:.9rem}.detail .sev{white-space:normal!important;font-size:.72rem!important;padding:.15rem .4rem!important;display:inline-block}
.footer-bar{grid-template-columns:repeat(4,1fr)!important}
.card,.kpi,.topbar,.footer-bar,.task-row,.plan-row{break-inside:avoid}
#dbody{display:block!important}.tgbtn{display:none!important}.tw{overflow:visible}.detail{min-width:0}.dcards{display:none!important}.tw:has(.detail){display:block!important}.detail{display:table!important}
}
html:not(.ok) .page{display:none}html.ok #gate{display:none}
#gate{position:fixed;inset:0;z-index:999;display:flex;align-items:center;justify-content:center;padding:1.2rem;background:radial-gradient(1200px 600px at 20% 0%,#dbeafe 0%,transparent 60%),radial-gradient(900px 500px at 100% 100%,#ede9fe 0%,transparent 55%),#eef2f7}
.gbox{width:100%;max-width:25rem;background:#fff;border:1px solid var(--border);border-radius:1.1rem;padding:1.8rem 1.6rem 1.3rem;box-shadow:0 20px 50px rgba(15,23,42,.12);text-align:center;animation:gin .5s ease}
@keyframes gin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.gbox .logo{margin:0 auto .9rem}.gbox h1{font-size:1.15rem;font-weight:800;margin:0 0 .25rem;color:#0f172a}.gbox p{font-size:.85rem;color:var(--muted);margin:0 0 1.1rem}
.gbox label{display:block;text-align:left;font-size:.85rem;font-weight:700;color:#1e3a8a;margin-bottom:.45rem}
.gbox input{width:100%;box-sizing:border-box;font:inherit;font-size:.95rem;padding:.7rem .9rem;border:1px solid #cbd5e1;border-radius:.7rem;outline:none;transition:border-color .15s,box-shadow .15s}
.gbox input:focus{border-color:#3b82f6;box-shadow:0 0 0 4px rgba(59,130,246,.15)}
.gbox button{width:100%;margin-top:.8rem;font:inherit;font-weight:700;font-size:.95rem;color:#fff;background:linear-gradient(180deg,#3b82f6,#2563eb);border:0;border-radius:.7rem;padding:.72rem;cursor:pointer;box-shadow:0 6px 16px rgba(37,99,235,.25)}
.gbox button:hover{filter:brightness(1.05)}.gerr{min-height:1.1rem;margin-top:.6rem;font-size:.8rem;font-weight:600;color:#b91c1c}
.gbox.shake{animation:gsh .35s}@keyframes gsh{25%{transform:translateX(-7px)}50%{transform:translateX(7px)}75%{transform:translateX(-4px)}}
.gbox .mark{margin:.9rem 0 0}

/* ---- Hướng dẫn lần đầu ---- */
#tour{position:fixed;inset:0;z-index:9000;pointer-events:none;display:none}
#tour.on{display:block}
#tour .t-catch{position:fixed;inset:0;pointer-events:auto;background:transparent}
#tour .t-hole{position:fixed;border-radius:1rem;box-shadow:0 0 0 9999px rgba(15,23,42,.58);transition:all .35s cubic-bezier(.2,.8,.2,1);pointer-events:none;outline:3px solid #fbbf24;outline-offset:3px}
#tour .t-hole.none{left:50%!important;top:42%!important;width:0!important;height:0!important;outline:none}
#tour .t-box{position:fixed;width:min(23rem,calc(100vw - 1.5rem));background:#fffdf7;border:1px solid #fde4b0;border-radius:1.25rem;box-shadow:0 24px 50px -16px rgba(15,23,42,.45);padding:1rem 1.05rem .85rem;pointer-events:auto;transition:top .35s cubic-bezier(.2,.8,.2,1),left .35s cubic-bezier(.2,.8,.2,1),opacity .2s;font-size:.88rem;color:#1e293b}
#tour .t-box::before{content:'';position:absolute;width:14px;height:14px;background:#fffdf7;border-left:1px solid #fde4b0;border-top:1px solid #fde4b0;transform:rotate(45deg);left:var(--ax,50%);margin-left:-7px;display:var(--ad,none)}
#tour .t-box.up::before{top:-8px}#tour .t-box.dn::before{bottom:-8px;transform:rotate(225deg)}
#tour .t-top{display:flex;align-items:center;gap:.5rem;margin-bottom:.45rem;font-size:.72rem;font-weight:700;color:#94a3b8}
#tour .t-dots{display:flex;gap:4px}#tour .t-dots i{width:6px;height:6px;border-radius:9px;background:#fde7b0;transition:all .25s}#tour .t-dots i.on{width:18px;background:#f59e0b}#tour .t-dots i.dn{background:#fbbf24}
#tour .t-row{display:flex;gap:.75rem;align-items:flex-start}
#tour .t-mas{flex:0 0 3.3rem;width:3.3rem;height:3.3rem;border-radius:1rem;background:linear-gradient(160deg,#fff,#e3edff);box-shadow:0 6px 14px -6px rgba(37,99,235,.45),inset 0 0 0 2px #fff;padding:.28rem;animation:chBob 3.4s ease-in-out infinite}
#tour .t-mas svg{width:100%;height:100%;overflow:visible}
#tour h4{margin:.05rem 0 .3rem;font-size:1.02rem;font-weight:800;color:#1e3a8a}
#tour p{margin:0;line-height:1.5;color:#334155}
#tour .t-act{display:flex;align-items:center;gap:.45rem;margin-top:.85rem}
#tour .t-skip{background:none;border:0;color:#64748b;font:inherit;font-size:.8rem;font-weight:600;cursor:pointer;padding:.3rem .2rem;margin-right:auto}
#tour .t-prev,#tour .t-next{font:inherit;font-weight:800;border-radius:.8rem;cursor:pointer;padding:.48rem .9rem;font-size:.85rem}
#tour .t-prev{background:#fff;border:1.5px solid #fcd34d;color:#b45309}
#tour .t-next{background:linear-gradient(180deg,#fbbf24,#f59e0b);border:0;color:#fff;box-shadow:0 4px 0 #d97706;text-shadow:0 1px 0 rgba(0,0,0,.12)}
#tour .t-next:active{transform:translateY(2px);box-shadow:0 2px 0 #d97706}
#tour .t-prev[hidden]{display:none}
html.touring #st-tip{display:none!important}
@media(max-width:640px){#tour .t-box{left:.75rem!important;right:.75rem;width:auto;font-size:.84rem}#tour .t-mas{flex-basis:2.8rem;width:2.8rem;height:2.8rem}}
@media(prefers-reduced-motion:reduce){#tour .t-hole,#tour .t-box{transition:none}#tour .t-mas{animation:none}}
</style><script>try{if(localStorage.getItem('sd_gate_v2')==='9f7f7b7bc9dca3b1115a783cc90f390847c2767a117a3b33d6527812803b2a68')document.documentElement.classList.add('ok')}catch(e){}</script></head><body><div id="gate"><form class="gbox" id="gform" autocomplete="off"><div class="logo">SDF</div><h1>Xác thực truy cập</h1><p>Trả lời câu hỏi để xem dashboard</p><label for="gans">Đây là báo cáo dịch vụ gì?</label><input id="gans" type="text" placeholder="Nhập tên dịch vụ…" autocomplete="off" autocapitalize="off" spellcheck="false"><button type="submit" id="gok">Vào xem</button><div class="gerr" id="gerr"></div><div class="mark">Made by <b>cusuhao</b></div></form></div>
<div class="page">

<div id="g-ov"><div class="topbar"><div class="tb-bg" aria-hidden="true"><svg viewBox="240 4 420 250" preserveAspectRatio="xMaxYMid slice"><defs><filter id="tbblur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.6"/></filter><linearGradient id="tbh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient><linearGradient id="tbs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#60a5fa"/><stop offset="1" stop-color="#2563eb"/></linearGradient></defs>
<g filter="url(#tbblur)" opacity=".5">
<rect x="250" y="14" width="420" height="230" rx="16" fill="#fff" stroke="#c7d7f5" stroke-width="2"/>
<rect x="250" y="14" width="420" height="26" rx="16" fill="#e6efff"/><circle cx="270" cy="27" r="4.5" fill="#f87171"/><circle cx="285" cy="27" r="4.5" fill="#fbbf24"/><circle cx="300" cy="27" r="4.5" fill="#34d399"/><rect x="320" y="21" width="170" height="12" rx="6" fill="#fff"/>
<rect x="268" y="52" width="70" height="10" rx="5" fill="#2563eb"/><rect x="430" y="53" width="38" height="8" rx="4" fill="#94a3b8"/><rect x="476" y="53" width="38" height="8" rx="4" fill="#94a3b8"/><rect x="522" y="53" width="38" height="8" rx="4" fill="#94a3b8"/><rect x="574" y="49" width="60" height="16" rx="8" fill="url(#tbh)"/>
<rect x="262" y="76" width="396" height="130" rx="12" fill="url(#tbh)" opacity=".18"/>
<rect x="282" y="96" width="150" height="16" rx="6" fill="#1e3a8a"/><rect x="282" y="120" width="190" height="9" rx="4.5" fill="#64748b"/><rect x="282" y="135" width="160" height="9" rx="4.5" fill="#64748b"/><rect x="282" y="158" width="86" height="24" rx="12" fill="url(#tbh)"/><rect x="376" y="158" width="70" height="24" rx="12" fill="#fff" stroke="#93c5fd" stroke-width="2"/>
<path d="M560 88 L606 104 L606 136 C606 164 586 182 560 192 C534 182 514 164 514 136 L514 104 Z" fill="url(#tbs)"/><path d="M542 138 L556 152 L582 124" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="612" y="96" width="34" height="58" rx="7" fill="#fff" stroke="#93c5fd" stroke-width="2"/><circle cx="629" cy="118" r="9" fill="#fecaca"/><path d="M624 113 L634 123 M634 113 L624 123" stroke="#ef4444" stroke-width="2.6" stroke-linecap="round"/><rect x="619" y="134" width="20" height="5" rx="2.5" fill="#cbd5e1"/>
</g></svg></div>
 <div class="tb-top"><div class="brand"><div class="logo chibi-logo"><svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="csh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cb3ff"/><stop offset="1" stop-color="#2f6bf0"/></linearGradient></defs><path d="M32 5 C40 9 48 11 55 11 C56 32 52 48 32 59 C12 48 8 32 9 11 C16 11 24 9 32 5 Z" fill="url(#csh)" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round"/><ellipse cx="22" cy="18" rx="7" ry="3.5" fill="#fff" opacity=".45" transform="rotate(-25 22 18)"/><ellipse cx="18.5" cy="37" rx="4.4" ry="2.6" fill="#ffb3c7" opacity=".8"/><ellipse cx="45.5" cy="37" rx="4.4" ry="2.6" fill="#ffb3c7" opacity=".8"/><g class="ch-eyes"><ellipse cx="24.5" cy="30" rx="3.6" ry="4.8" fill="#10224d"/><ellipse cx="39.5" cy="30" rx="3.6" ry="4.8" fill="#10224d"/><circle cx="25.8" cy="28.2" r="1.4" fill="#fff"/><circle cx="40.8" cy="28.2" r="1.4" fill="#fff"/></g><path d="M28.5 38 Q32 41.5 35.5 38" fill="none" stroke="#10224d" stroke-width="2" stroke-linecap="round"/></svg><span class="ch-tag">SDF</span></div><div><div class="eyebrow"><span>📋 Dashboard · Báo cáo công việc tuần</span></div><div class="title">VNPT S-Defender <span class="ti-sp">✨</span></div></div></div>
  <div class="tb-act"><div class="jwrap"><button id="jpg" class="pdfbtn" type="button" aria-haspopup="true" aria-expanded="false"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg><span>Xuất ảnh JPG</span><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg></button><div class="jmenu" id="jmenu" hidden><button type="button" data-g="a4">Báo cáo tuần tổng hợp A4 (1 trang)<small>Tóm gọn nội dung chính, khổ A4 dọc</small></button><button type="button" data-g="g-ov">Ảnh tổng quan<small>Chỉ số, biểu đồ tròn, kết quả hoàn thành</small></button><button type="button" data-g="g-pr">Ảnh tiến độ &amp; theo dõi<small>Đang triển khai, vướng mắc, sắp đến hạn</small></button><button type="button" data-g="g-rv">Ảnh sản lượng &amp; doanh thu<small>Chỉ số, biểu đồ theo tháng, tỉnh, gói</small></button><button type="button" data-g="g-dt">Ảnh danh mục chi tiết<small>Bảng đầy đủ các đầu việc</small></button><button type="button" data-g="all">Ảnh toàn bộ trang<small>Gộp tất cả</small></button></div></div>
  <button id="rld" class="pdfbtn rld" type="button" title="Tải lại dữ liệu mới nhất" aria-label="Tải lại dữ liệu mới nhất"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 4v5h-5"/></svg><span>Tải lại</span></button>
  <button id="pdf" class="pdfbtn" type="button"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0l-4.5-4.5M12 15l4.5-4.5M4 20h16"/></svg>Xuất PDF</button></div></div>
 <div class="tb-meta"><div class="tb-pills"><span class="pill pl-own" id="p-own"></span><span class="pill pl-week" id="p-week"></span><span class="pill pl-dept" id="p-dept"></span><span class="status" id="p-st"></span></div>
  <div class="tb-sync noexp" id="p-sync"><span class="pulse"></span><span id="p-sync-t">Đang đồng bộ dữ liệu nguồn…</span></div>
  </div>
</div>
<div class="toolbar noexp"><div class="tabs"><a href="#g-ov" style="--tc:#2563eb"><i></i>Tổng quan</a><a href="#g-rv" class="t-rv" style="--tc:#ea580c"><i></i>Doanh thu</a><a href="#dr-card" class="t-rv" style="--tc:#0891b2"><i></i>Báo cáo ngày</a><a href="#g-tb" class="t-rv" style="--tc:#0d9488"><i></i>Thuê bao</a><a href="#" id="tab-wk" style="--tc:#db2777" title="Tải ảnh báo cáo tuần tổng hợp toàn trang (A4)"><i></i>Báo cáo tuần</a><a href="#g-pr" class="t-pr" style="--tc:#16a34a"><i></i>Tiến độ</a><a href="#g-dt" class="t-pr" style="--tc:#7c3aed"><i></i>Chi tiết</a></div><div class="tbtns"><button type="button" id="colAll">Thu gọn tất cả</button><button type="button" id="expAll">Mở rộng tất cả</button></div></div>
<div id="rvk"><div class="grp-label">Sản lượng &amp; doanh thu <small id="rv-range"></small></div><div class="kpi-row" id="rv-kpis"></div></div>
<div id="prk"><div class="grp-label">Tiến độ công việc</div>
<div class="kpi-row" id="kpis"></div></div>


</div>
<div id="g-rp" style="margin-bottom:.9rem">
 <div class="rv-title"><span>Báo cáo SL-DT ngày</span></div>
 <div class="card" id="dr-card"><div class="card-head"><div class="card-title">Báo cáo SL-DT ngày</div><button class="xjbtn noexp" id="dr-jpg" type="button" title="Xuất ảnh JPG báo cáo SL-DT ngày" aria-label="Xuất ảnh JPG báo cáo SL-DT ngày"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg><span>JPG</span></button><div class="pk-ctl"><label class="pk-sel"><span>Ngày</span><select id="dr-day" aria-label="Ngày báo cáo"></select></label></div></div><div class="card-body" style="padding:0"><div class="dr-sech"><div class="seg" id="dr-src" role="tablist"><button type="button" data-v="rp" class="on">Report</button><button type="button" data-v="it">IT gửi</button><button type="button" data-v="cmp">So sánh</button></div><small id="dr-rph"></small></div><div class="tw"><table class="dvt drt" id="dr-tbl"><thead id="dr-head"></thead><tbody id="dr-body"></tbody></table></div></div></div>
 
</div>
<div id="g-tb" style="margin-bottom:.9rem">
 <div class="rv-title"><span>Tình trạng hoạt động thuê bao</span></div>
 <div class="card" id="tb-card"><div class="card-head"><div class="card-title">Tình trạng thuê bao theo tháng <small id="tb-note" style="font-weight:600;opacity:.75;text-transform:none;letter-spacing:0"></small></div><div class="pk-ctl"><div class="seg" id="tb-v" role="tablist"><button type="button" data-v="g" class="on">Theo nhóm</button><button type="button" data-v="p">Theo gói</button><button type="button" data-v="m">Theo tháng</button></div><label class="pk-sel" id="tb-ml"><span>Tháng</span><select id="tb-m" aria-label="Tháng"></select></label><label class="pk-sel" id="tb-fl" style="display:none"><span>Xem</span><select id="tb-f" aria-label="Nhóm hoặc gói"></select></label></div></div>
 <div class="card-body"><div class="kpi-row" id="tb-kpis"></div><div class="tw tbw"><table class="dvt tbt"><thead><tr><th id="tb-c1">Nhóm / gói</th><th>TB đầu kỳ</th><th>PTM</th><th>TB cuối kỳ</th><th>Tỷ lệ gia hạn</th><th>Tỷ lệ rời gói</th><th>Hủy PTM 7 ngày</th><th>Hủy PTM 30 ngày</th><th>MAU</th><th>Tỷ lệ MAU</th></tr></thead><tbody id="tb-body"></tbody></table></div>
 <div class="tb-foot">Tỷ lệ gia hạn = gia hạn thành công ÷ lượt đến hạn · Tỷ lệ rời gói = (đầu kỳ + PTM − cuối kỳ) ÷ (đầu kỳ + PTM) · Hủy PTM 7/30 ngày = PTM hủy trong 7/30 ngày ÷ PTM · Tỷ lệ MAU = MAU ÷ (đầu kỳ + PTM).</div></div></div>
</div>
<div id="g-rv" style="margin-bottom:.9rem">
 <div class="rv-title"><span>Biểu đồ sản lượng &amp; doanh thu S-Defender</span></div>
 <div class="grid-2" style="margin-bottom:.9rem">
  <div class="card"><div class="card-head"><div class="card-title">Doanh thu theo tháng (triệu đồng)</div></div><div class="card-body"><div class="chart-wrap"><canvas id="rv-m"></canvas></div></div></div>
  <div class="card"><div class="card-head"><div class="card-title">Sản lượng theo tháng (gói)</div></div><div class="card-body"><div class="chart-wrap"><canvas id="rv-s"></canvas></div></div></div>
 </div>
 <div class="grid-2" style="margin-bottom:.9rem">
  <div class="card"><div class="card-head"><div class="card-title" id="rv-tt">Top 10 tỉnh theo sản lượng</div><select id="rv-msel" class="msel" aria-label="Chọn tháng"></select></div><div class="card-body"><div class="chart-wrap" style="height:19rem"><canvas id="rv-t"></canvas></div></div></div>
  <div class="card"><div class="card-head"><div class="card-title" id="rv-pt">Top 10 tỉnh theo doanh thu gói cước lũy kế (triệu đồng)</div><select id="rv-psel" class="msel" aria-label="Chọn tháng"></select></div><div class="card-body"><div class="chart-wrap" style="height:19rem"><canvas id="rv-p"></canvas></div></div></div>
 </div>
 <div class="grid-2 eqh" style="margin-bottom:.9rem">
  <div class="card"><div class="card-head"><div class="card-title">Doanh thu gói cước theo dịch vụ &amp; tháng (triệu đồng)</div></div><div class="card-body"><div class="chart-wrap" style="height:20rem"><canvas id="rv-d"></canvas></div></div></div>
  <div class="card"><div class="card-head"><div class="card-title">Cơ cấu sản lượng theo gói</div></div><div class="card-body"><div class="chart-wrap" style="height:16rem"><canvas id="rv-g"></canvas></div><div class="legend-row" id="rv-gl"></div></div></div>
 </div>
 <div class="card"><div class="card-head"><div class="card-title">Doanh thu theo từng dịch vụ (gói cước)</div><button class="xjbtn noexp" id="dv-jpg" type="button" title="Xuất ảnh JPG riêng bảng này" aria-label="Xuất ảnh JPG riêng bảng này"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg><span>JPG</span></button><div class="pk-ctl dv-ctl"><label class="pk-sel"><span>Kỳ</span><select id="dv-per" aria-label="Kỳ"></select></label><label class="pk-sel wk-sel" id="dv-wl"><span>Tuần</span><select id="dv-wk" aria-label="Tuần"></select></label><label class="pk-sel wk-sel" id="dv-dl"><span>Ngày</span><select id="dv-dy" aria-label="Ngày"></select></label></div></div><div class="card-body" style="padding:0"><div class="tw"><table class="dvt"><thead id="dv-head"></thead><tbody id="dv-body"></tbody></table></div></div></div>
 <div class="card kn-card" style="margin-top:.9rem"><div class="card-head"><div class="card-title"><span><span id="kn-tt">Sản lượng</span> theo kênh bán · gói S-Defender</span> <small id="kn-range" style="font-weight:600;opacity:.75;text-transform:none;letter-spacing:0"></small></div><div class="pk-ctl"><div class="seg" id="kn-m" role="tablist"><button type="button" data-v="sl" class="on">📦 Sản lượng</button><button type="button" data-v="dt">💰 Doanh thu</button></div></div></div><div class="card-body">
  <div class="kn-grp" id="kn-grp"></div>
  <div class="kn-grid"><div><div class="kn-sub" id="kn-s1">Sản lượng lũy kế theo kênh bán</div><div class="chart-wrap" id="kn-cw" style="height:20rem"><canvas id="rv-k"></canvas></div></div>
  <div><div class="kn-sub" id="kn-s2">Sản lượng theo tháng & nhóm kênh</div><div class="knw"><table class="dvt knt"><thead id="kn-head"></thead><tbody id="kn-body"></tbody></table></div></div></div>
 </div></div>
 <div class="card pk-card" style="margin-top:.9rem"><div class="card-head"><div class="card-title">Chi tiết kênh bán theo gói</div>
  <div class="pk-ctl"><div class="seg" id="pk-m" role="tablist"><button type="button" data-v="sl" class="on">📦 Sản lượng</button><button type="button" data-v="dt">💰 Doanh thu</button></div><label class="pk-sel"><span>Kỳ</span><select id="pk-p" aria-label="Kỳ"></select></label><label class="pk-sel wk-sel" id="pk-wl"><span>Tuần</span><select id="pk-wk" aria-label="Tuần"></select></label></div></div>
  <div class="card-body"><div class="pk-legend" id="pk-ins"></div><div class="knw pkw" id="pk-wrap"><table class="dvt knt pkt"><thead id="pk-head"></thead><tbody id="pk-body"></tbody><tfoot id="pk-foot"></tfoot></table></div><div class="pv-hint pk-hint" id="pk-hint">↕ Lướt trong bảng để xem các gói chu kỳ dài</div></div></div>
 <div class="card pv-card" style="margin-top:.9rem"><div class="card-head"><div class="card-title">Sản lượng gói theo tỉnh</div>
  <div class="pk-ctl pv-ctl"><label class="pk-sel"><span>Kỳ</span><select id="pv-per" aria-label="Kỳ"></select></label></div></div>
  <div class="card-body"><div class="pk-legend" id="pv-ins"></div><div class="knw pvw" id="pv-wrap"><table class="dvt knt pvt"><thead id="pv-head"></thead><tbody id="pv-body"></tbody><tfoot id="pv-foot"></tfoot></table></div>
  <div class="pv-hint" id="pv-hint">↕ Lướt trong bảng để xem các tỉnh còn lại</div></div></div>
</div>
<div id="g-pr"><div class="grid-main">
 <div class="card"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 11-9-9"/><path d="M21 3v9h-9"/></svg>Trạng thái tổng quan</div></div>
  <div class="card-body"><div class="donut-wrap"><canvas id="donut"></canvas><div class="donut-center"><div class="donut-pct" id="d-pct"></div><div class="donut-label">Hoàn thành</div></div></div><div class="legend-row" id="d-leg"></div></div></div>
 <div class="card"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>Kết quả đã hoàn thành</div><span class="count" id="c-done"></span></div>
  <div class="card-body"><div class="task-list" id="done"></div></div></div>
</div>
<div class="grid-2">
 <div class="card"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg>Đang triển khai</div><span class="count" id="c-act"></span></div>
  <div class="card-body"><div class="prog-list" id="prog"></div></div></div>
 <div class="stack">
 <div class="card"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>Tiến độ trung bình theo người phụ trách</div></div>
  <div class="card-body"><div class="chart-wrap"><canvas id="owners"></canvas></div></div></div>
 <div class="card"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 9v4m0 4h.01M10.3 3.9L1.8 18a2 2 0 001.7 3h17a2 2 0 001.7-3L13.7 3.9a2 2 0 00-3.4 0z"/></svg>Vướng mắc / Rủi ro</div><span class="count" id="c-risk"></span></div>
  <div class="card-body"><div class="tw"><table class="risk-table"><thead><tr><th>Đầu việc</th><th>Vướng mắc</th><th>Phụ trách</th></tr></thead><tbody id="risks"></tbody></table></div></div></div>
</div></div>

<div style="margin-bottom:.9rem">
 <div class="card"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>Việc cần theo dõi · sắp đến hạn</div><span class="count" id="c-plan"></span></div>
  <div class="card-body"><div class="plan-list" id="plan"></div>
  <div class="plan-leg"><span><i class="p-dot p-h"></i>Cao (≤ 7 ngày hoặc trễ)</span><span><i class="p-dot p-m"></i>Trung bình (≤ 14 ngày)</span><span><i class="p-dot p-l"></i>Bình thường</span></div></div></div>
</div>
</div>
<div id="g-dt"><div class="card" style="margin-bottom:.9rem"><div class="card-head"><div class="card-title"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h18M3 12h18M3 19h18"/></svg>Danh sách chi tiết đầu việc</div><div style="display:flex;align-items:center;gap:.6rem"><span class="count" id="c-all"></span><button id="tgd" class="tgbtn" type="button" aria-expanded="false">Hiện</button></div></div><div id="dbody" hidden>
 <div class="tw"><table class="detail"><thead><tr><th>STT</th><th>Đầu việc</th><th>Phụ trách</th><th>Trạng thái</th><th>Tiến độ</th><th>Bắt đầu</th><th>Deadline</th><th>Kết quả / Sản phẩm đầu ra</th></tr></thead><tbody id="all"></tbody></table></div><div class="dcards" id="allm"></div></div></div>
<div class="note" id="note"></div></div>
<div class="mark">Made by <b>cusuhao</b><div class="copy">© 2026 cusuhao. All rights reserved</div></div>
</div>

<div id="sdfStar" class="noexp"><div class="st-tip" id="st-tip">Chạm vào tớ để chọn chế độ xem nhé! ✨</div>
<div class="st-menu" id="st-menu" role="menu"><div class="st-h">Chọn chế độ xem</div>
<button type="button" data-v="rv" role="menuitem"><span class="st-ic" style="background:#fff1e6">💰</span><span><b>Doanh thu &amp; sản lượng</b><small>Chỉ xem số liệu kinh doanh</small></span></button>
<button type="button" data-v="pr" role="menuitem"><span class="st-ic" style="background:#e9f8ef">📋</span><span><b>Tiến độ công việc</b><small>Chỉ xem đầu việc &amp; tiến độ</small></span></button>
<button type="button" data-v="all" role="menuitem"><span class="st-ic" style="background:#eef4ff">✨</span><span><b>Xem tất cả</b><small>Doanh thu trước, tiến độ sau</small></span></button><button type="button" id="st-tour" role="menuitem" style="margin-top:.25rem;border-top:1px dashed #fde4b0;border-radius:0 0 .8rem .8rem"><span class="st-ic" style="background:#fdf2f8">🧭</span><span><b>Xem hướng dẫn</b><small>Đi một vòng giới thiệu các mục</small></span></button></div>
<button type="button" class="st-btn" id="st-btn" aria-label="Chọn chế độ xem" aria-haspopup="menu"><svg viewBox="0 0 100 100" aria-hidden="true"><defs><radialGradient id="stg" cx="42%" cy="38%" r="70%"><stop offset="0" stop-color="#fff8c2"/><stop offset=".45" stop-color="#ffd84a"/><stop offset="1" stop-color="#f6a723"/></radialGradient></defs>
<g class="st-body"><path d="M50.0 17.0 L66.5 33.3 L87.1 43.9 L76.6 64.7 L72.9 87.6 L50.0 84.0 L27.1 87.6 L23.4 64.7 L12.9 43.9 L33.5 33.3 Z" fill="#e8920f" stroke="#e8920f" stroke-width="19" stroke-linejoin="round"/><path d="M50.0 17.0 L66.5 33.3 L87.1 43.9 L76.6 64.7 L72.9 87.6 L50.0 84.0 L27.1 87.6 L23.4 64.7 L12.9 43.9 L33.5 33.3 Z" fill="url(#stg)" stroke="url(#stg)" stroke-width="14" stroke-linejoin="round"/>
<ellipse cx="40" cy="44" rx="9" ry="5" fill="#fff" opacity=".55" transform="rotate(-25 40 44)"/>
<ellipse cx="33.5" cy="65.5" rx="5.6" ry="3.4" fill="#ff8fab" opacity=".6"/><ellipse cx="66.5" cy="65.5" rx="5.6" ry="3.4" fill="#ff8fab" opacity=".6"/>
<g class="st-eyes"><ellipse cx="41.5" cy="57" rx="4.8" ry="6.4" fill="#3a2414"/><ellipse cx="58.5" cy="57" rx="4.8" ry="6.4" fill="#3a2414"/><circle cx="43.3" cy="54.2" r="2" fill="#fff"/><circle cx="60.3" cy="54.2" r="2" fill="#fff"/><circle cx="40.4" cy="59.6" r=".9" fill="#fff" opacity=".8"/><circle cx="57.4" cy="59.6" r=".9" fill="#fff" opacity=".8"/></g>
<path d="M46 66.5 Q50 70.5 54 66.5" fill="none" stroke="#3a2414" stroke-width="2.2" stroke-linecap="round"/></g></svg></button></div>
<div id="tour" aria-live="polite"><div class="t-catch"></div><div class="t-hole none"></div><div class="t-box" role="dialog" aria-label="Hướng dẫn sử dụng"><div class="t-top"><span class="t-n"></span><span class="t-dots"></span></div><div class="t-row"><div class="t-mas"></div><div><h4 class="t-h"></h4><p class="t-p"></p></div></div><div class="t-act"><button type="button" class="t-skip">Bỏ qua</button><button type="button" class="t-prev" aria-label="Quay lại">←</button><button type="button" class="t-next">Tiếp →</button></div></div></div>
<script>
let D=__DATA__;
let REV=__REV__;
let CH={};
const $=id=>document.getElementById(id);
const esc=x=>String(x==null?'':x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const pd=s=>{const[a,b,c]=String(s).split('/').map(Number);return(a&&b&&c)?new Date(c,b-1,a):new Date(2099,0,1)};
const f2=d=>String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0');
const pad=n=>String(n).padStart(2,'0');
const IC={
 ok:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>',
 run:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 11-3-6.7"/><path d="M21 3v6h-6"/></svg>',
 warn:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 9v4m0 4h.01M10.3 3.9L1.8 18a2 2 0 001.7 3h17a2 2 0 001.7-3L13.7 3.9a2 2 0 00-3.4 0z"/></svg>',
 tgt:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/></svg>',
 user:'<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/></svg>',
 cal:'<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 org:'<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18M5 21V7l7-4 7 4v14M9 21v-6h6v6"/></svg>'};
const SC={'Hoàn thành':'#22c55e','Đang triển khai':'#3b82f6','Chưa bắt đầu':'#94a3b8','Trễ':'#ef4444','Tạm dừng':'#f59e0b'};
const SK={'Hoàn thành':'s-green','Đang triển khai':'s-blue','Chưa bắt đầu':'s-gray','Trễ':'s-red','Tạm dừng':'s-yel'};
function isoWeek(d){const t=new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()));const n=t.getUTCDay()||7;t.setUTCDate(t.getUTCDate()+4-n);const y=new Date(Date.UTC(t.getUTCFullYear(),0,1));return Math.ceil(((t-y)/864e5+1)/7)}
function render(){
 const today=new Date();today.setHours(0,0,0,0);
 const T=D.tasks.slice().sort((a,b)=>pd(a.deadline)-pd(b.deadline));
 const n=T.length,days=t=>Math.round((pd(t.deadline)-today)/864e5);
 const done=T.filter(t=>t.status==='Hoàn thành'),open=T.filter(t=>t.status!=='Hoàn thành');
 const act=T.filter(t=>t.status==='Đang triển khai');
 const late=open.filter(t=>days(t)<0),soon=open.filter(t=>days(t)>=0&&days(t)<=7);
 const risks=T.filter(t=>(t.issue||'').trim()&&!/^\[/.test(t.issue.trim()));
 const avgAct=act.length?act.reduce((s,t)=>s+(t.progress||0),0)/act.length:0;
 const rate=n?Math.round(done.length/n*100):0;
 const owners=[...new Set(T.flatMap(t=>t.owner.split(',').map(x=>x.trim()).filter(Boolean)))];
 const depts=[...new Set(T.map(t=>t.dept).filter(Boolean))];
 // topbar
 const mon=new Date(today);mon.setDate(today.getDate()-((today.getDay()+6)%7));const fri=new Date(mon);fri.setDate(mon.getDate()+4);
 $('p-own').innerHTML=IC.user+'<b>'+esc(owners.join(' · '))+'</b>';
 $('p-week').innerHTML=IC.cal+'<b>Tuần '+isoWeek(today)+' · '+pad(mon.getDate())+'–'+f2(fri)+'/'+fri.getFullYear()+'</b>';
 $('p-dept').innerHTML=IC.org+'<b>'+esc(depts.join(', ')||'Ban Sản phẩm')+'</b>';
 const st=late.length?['red','Cần xử lý']:(risks.length||soon.length)?['yellow','Chú ý']:['green','Ổn định'];
 $('p-st').className='status '+st[0];$('p-st').innerHTML='<span class="pulse"></span>'+st[1];
 // kpis
 const nrisk=risks.length+late.length;
 $('kpis').innerHTML=[
  {c:'teal',icon:KI.ok,anim:'ic-pop',to:done.length,kind:'int',label:'Việc hoàn thành',sub:'Tổng: '+n+' đầu việc'},
  {c:'cyan',icon:KI.run,anim:'ic-spin',to:act.length,kind:'int',label:'Đang triển khai',sub:'TB tiến độ: '+Math.round(avgAct)+'%',side:ringSVG(avgAct)},
  nrisk?{c:'red',icon:KI.warn,anim:'ic-wig',to:nrisk,kind:'int',label:'Rủi ro cần xử lý',sub:risks.length?risks.length+' vướng mắc'+(late.length?' · '+late.length+' trễ hạn':''):late.length+' việc trễ hạn'}:{c:'amber',icon:KI.shield,anim:'ic-pop',to:0,kind:'int',label:'Rủi ro cần xử lý',sub:'Không có vướng mắc'},
  {c:'pink',icon:KI.pie,anim:'ic-bob',to:rate,kind:'pct',label:'Tỉ lệ hoàn thành',sub:done.length+'/'+n+' đầu việc xong',side:ringSVG(rate)}
 ].map(tile).join('');animateTiles($('kpis'));
 // donut
 const sts=Object.keys(SC).map(s=>({s,v:T.filter(t=>t.status===s).length})).filter(x=>x.v);
 $('d-pct').textContent=rate+'%';
 $('d-leg').innerHTML=sts.map(x=>`<div class="legend-item"><span class="dot" style="background:${SC[x.s]}"></span>${x.s} (${x.v})</div>`).join('');
 draw('donut',{type:'doughnut',data:{labels:sts.map(x=>x.s),datasets:[{data:sts.map(x=>x.v),backgroundColor:sts.map(x=>SC[x.s]),borderColor:'#fff',borderWidth:3,hoverOffset:6}]},
  options:{cutout:'72%',plugins:{legend:{display:false},tooltip:tt(c=>' '+c.label+': '+c.raw+' việc')},animation:{duration:700}}});
 // done list
 $('c-done').textContent=done.length;
 $('done').innerHTML=done.length?done.map(t=>`<div class="task-row"><span class="task-check">${IC.ok}</span><div class="task-info"><div class="task-name">${esc(t.name)}</div><div class="task-desc">Kết quả: ${esc(t.output||'—')} · ${esc(t.owner)}</div></div><span class="tag tag-done">Xong</span></div>`).join(''):'<div class="empty">Chưa có đầu việc hoàn thành.</div>';
 // progress
 $('c-act').textContent=act.length;
 const col=t=>days(t)<0?'#dc2626':days(t)<=7?'#d97706':'#2563eb';
 $('prog').innerHTML=act.length?act.map(t=>{const p=t.progress,d=days(t),dl=d<0?'trễ '+(-d)+' ngày':d===0?'hạn hôm nay':'còn '+d+' ngày';
  return `<div><div class="prog-top"><span class="prog-name">${esc(t.name)}</span><span class="prog-pct" style="color:${col(t)}">${p==null?'Chưa cập nhật':p+'%'}</span></div><div class="prog-bar"><div class="prog-fill" style="width:${p||0}%;background:${col(t)}"></div></div><div class="prog-meta">Deadline: ${esc(t.deadline)} (${dl}) · ${esc(t.owner)}</div></div>`}).join(''):'<div class="empty">Không có đầu việc đang triển khai.</div>';
 // owners chart
 const od=owners.map(o=>{const ts=T.filter(t=>t.owner.split(',').map(x=>x.trim()).includes(o));return{o,n:ts.length,a:ts.reduce((s,t)=>s+(t.progress||0),0)/ts.length}});
 draw('owners',{type:'bar',data:{labels:od.map(x=>x.o),datasets:[{label:'Tiến độ TB (%)',data:od.map(x=>Math.round(x.a)),backgroundColor:['#3b82f6','#f59e0b','#10b981','#8b5cf6','#ec4899'],borderRadius:6,borderSkipped:false,maxBarThickness:56}]},
  options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false},tooltip:tt(c=>' '+c.raw+'% · '+od[c.dataIndex].n+' đầu việc')},
   scales:{y:{min:0,max:100,grid:{color:'#f1f5f9'},ticks:{color:'#94a3b8',font:{size:11},callback:v=>v+'%'}},x:{grid:{display:false},ticks:{color:'#475569',font:{size:11}}}},animation:{duration:700}}});
 // risks
 $('c-risk').textContent=risks.length;
 $('risks').innerHTML=risks.length?risks.map(t=>`<tr><td class="n">${esc(t.name)}</td><td>${esc(t.issue)}</td><td>${esc(t.owner)}</td></tr>`).join(''):'<tr><td colspan="3"><span class="empty">✓ Không có vướng mắc tuần này</span></td></tr>';
 // plan
 $('c-plan').textContent=open.length;
 $('plan').innerHTML=open.length?open.map(t=>{const d=days(t),c=d<=7?'p-h':d<=14?'p-m':'p-l',dl=d<0?'trễ '+(-d)+' ngày':d===0?'hạn hôm nay':'còn '+d+' ngày';
  return `<div class="plan-row"><span class="p-dot ${c}"></span><div><div class="plan-text">${esc(t.name)}</div><div class="plan-sub">Deadline: ${esc(t.deadline)} (${dl}) · ${esc(t.owner)}</div></div></div>`}).join(''):'<div class="empty">Không còn việc cần theo dõi.</div>';
 // detail table
 $('c-all').textContent=n;
 $('all').innerHTML=T.map((t,i)=>{const p=t.progress;return `<tr><td>${i+1}</td><td class="n">${esc(t.name)}</td><td>${esc(t.owner)}</td><td><span class="sev ${SK[t.status]||'s-gray'}">${esc(t.status)}</span></td><td><div class="bar-mini"><div class="prog-bar"><div class="prog-fill" style="width:${p||0}%;background:${SC[t.status]||'#94a3b8'}"></div></div><span>${p==null?'–':p+'%'}</span></div></td><td>${esc(t.start)}</td><td>${esc(t.deadline)}</td><td>${esc(t.output)}</td></tr>`}).join('');
 $('allm').innerHTML=T.map((t,i)=>{const p=t.progress;return `<div class="dc"><div class="dc-top"><div class="dc-name"><i>${i+1}.</i>${esc(t.name)}</div><span class="sev ${SK[t.status]||'s-gray'}">${esc(t.status)}</span></div><div class="dc-meta"><span>${esc(t.owner)}</span><span>${esc(t.start)} → ${esc(t.deadline)}</span></div><div class="bar-mini"><div class="prog-bar"><div class="prog-fill" style="width:${p||0}%;background:${SC[t.status]||'#94a3b8'}"></div></div><span>${p==null?'–':p+'%'}</span></div>${t.output?`<div class="dc-out">${esc(t.output)}</div>`:''}</div>`}).join('');
 $('note').textContent='Cập nhật '+D.updated+' · tự làm mới mỗi '+Math.round(CFG.POLL_MS/1000)+' giây';
}

function buildA4(){
 const today=new Date();today.setHours(0,0,0,0);
 const T=D.tasks.slice().sort((a,b)=>pd(a.deadline)-pd(b.deadline));
 const n=T.length,days=t=>Math.round((pd(t.deadline)-today)/864e5);
 const done=T.filter(t=>t.status==='Hoàn thành'),open=T.filter(t=>t.status!=='Hoàn thành'),act=T.filter(t=>t.status==='Đang triển khai');
 const late=open.filter(t=>days(t)<0),soon=open.filter(t=>days(t)>=0&&days(t)<=7);
 const risks=T.filter(t=>(t.issue||'').trim()&&!/^\[/.test(t.issue.trim()));
 const avgAct=act.length?Math.round(act.reduce((s,t)=>s+(t.progress||0),0)/act.length):0;
 const rate=n?Math.round(done.length/n*100):0;
 const owners=[...new Set(T.flatMap(t=>t.owner.split(',').map(x=>x.trim()).filter(Boolean)))];
 const depts=[...new Set(T.map(t=>t.dept).filter(Boolean))];
 const mon=new Date(today);mon.setDate(today.getDate()-((today.getDay()+6)%7));const fri=new Date(mon);fri.setDate(mon.getDate()+4);
 const st=late.length?['#fee2e2','#b91c1c','Cần xử lý']:(risks.length||soon.length)?['#fef3c7','#b45309','Chú ý']:['#dcfce7','#15803d','Ổn định'];
 const col=t=>days(t)<0?'#dc2626':days(t)<=7?'#d97706':'#2563eb';
 const dl=t=>{const d=days(t);return d<0?'trễ '+(-d)+' ngày':d===0?'hạn hôm nay':'còn '+d+' ngày'};
 const kp=(c,bg,num,lab,sub)=>`<div class="a-k" style="border-top:3px solid ${c}"><div class="a-kn" style="color:${c}">${num}</div><div class="a-kl">${lab}</div><div class="a-ks">${sub}</div></div>`;
 const sts=Object.keys(SC).map(x=>({s:x,v:T.filter(t=>t.status===x).length})).filter(x=>x.v);
 const R=52,C=2*Math.PI*R;let off=0;
 const arcs=sts.map(x=>{const len=x.v/n*C,e=`<circle cx="70" cy="70" r="${R}" fill="none" stroke="${SC[x.s]}" stroke-width="16" stroke-dasharray="${len} ${C-len}" stroke-dashoffset="${-off}" transform="rotate(-90 70 70)"/>`;off+=len;return e}).join('');
 const od=owners.map(o=>{const ts=T.filter(t=>t.owner.split(',').map(x=>x.trim()).includes(o));return{o,n:ts.length,a:Math.round(ts.reduce((s,t)=>s+(t.progress||0),0)/ts.length)}});
 const oc=['#3b82f6','#f59e0b','#10b981','#8b5cf6','#ec4899'];
 const groups={};open.forEach(t=>{(groups[t.deadline]=groups[t.deadline]||[]).push(t)});
 const gk=Object.keys(groups).sort((a,b)=>pd(a)-pd(b));
 const css=`<style>
 .a-pg{width:794px;height:1123px;overflow:hidden;background:#fff;color:#0f172a;font-family:"Be Vietnam Pro","Segoe UI",system-ui,sans-serif;font-size:var(--fs,12.5px);line-height:1.4;padding:26px 30px 20px;box-sizing:border-box;display:flex;flex-direction:column;gap:11px;position:relative}
 .a-pg *{box-sizing:border-box}
 .a-hd{display:flex;align-items:center;gap:14px;padding-bottom:10px;border-bottom:2px solid #2563eb}
 .a-lg{width:48px;height:48px;border-radius:12px;background:#e2eeff;color:#2563eb;font-weight:800;font-size:17px;display:flex;align-items:center;justify-content:center;letter-spacing:-.02em}
 .a-ey{font-size:9.5px;letter-spacing:.08em;text-transform:uppercase;color:#64748b;font-weight:600}
 .a-tt{font-size:22px;font-weight:800;letter-spacing:-.01em;line-height:1.15}
 .a-mt{margin-left:auto;text-align:right;font-size:10.5px;color:#475569;line-height:1.55}.a-mt b{color:#0f172a}
 .a-st{display:inline-block;border-radius:99px;padding:1px 10px;font-weight:700;font-size:10px;margin-top:2px}
 .a-kr{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}
 .a-k{border:1px solid #e2e8f0;border-radius:10px;padding:8px 11px;background:#f8fafc}.a-kn{font-size:25px;font-weight:800;line-height:1.1}.a-kn small{font-size:13px}.a-kl{font-weight:700;font-size:10px;text-transform:uppercase;letter-spacing:.04em;color:#334155}.a-ks{font-size:9.5px;color:#64748b}
 .a-2{display:grid;grid-template-columns:1fr 1.25fr;gap:9px}
 .a-c{border:1px solid #e2e8f0;border-radius:10px;padding:9px 13px;background:#fff}
 .a-h{font-size:10.5px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:#1e3a8a;margin-bottom:6px;display:flex;justify-content:space-between;align-items:center}.a-h i{font-style:normal;background:#eef2ff;border-radius:99px;padding:0 8px;color:#334155;font-weight:700}
 .a-dn{display:flex;align-items:center;gap:12px}.a-lgd div{display:flex;align-items:center;gap:6px;margin:3px 0;font-size:10.5px}.a-lgd i{width:9px;height:9px;border-radius:3px;display:inline-block}
 .a-ob{margin:5px 0}.a-ob .t{display:flex;justify-content:space-between;font-size:10.5px;font-weight:600}.a-ob .t span{color:#64748b;font-weight:500}
 .a-bar{height:7px;border-radius:99px;background:#eaeef5;overflow:hidden;margin-top:3px}.a-bar div{height:100%;border-radius:99px}
 .a-rk{margin-top:7px;padding-top:6px;border-top:1px dashed #e2e8f0;font-size:10.5px;color:#475569}
 .a-r{display:grid;grid-template-columns:1fr 150px 40px;gap:4px 10px;align-items:center;padding:4px 0;border-top:1px solid #f1f5f9}.a-r:first-of-type{border-top:0}
 .a-r .nm{font-weight:600;font-size:10.8px;line-height:1.3}.a-r .mt{font-size:9.3px;color:#64748b}.a-r .pc{font-weight:800;text-align:right;font-size:11.5px}
 .a-d{display:flex;gap:8px;align-items:flex-start;padding:4px 0;border-top:1px solid #f1f5f9}.a-d:first-of-type{border-top:0}.a-d b{color:#15803d}
 .a-ms{display:flex;gap:8px;padding:3px 0;font-size:10.5px;align-items:baseline}.a-ms b{min-width:140px}
 .a-rg{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.a-rl{font-size:9.5px;color:#64748b;text-transform:uppercase;letter-spacing:.03em;font-weight:600}.a-rv{font-size:17px;font-weight:800;color:#1d4ed8;line-height:1.2}.a-rs{font-size:9.5px;color:#64748b}
 .a-ft{margin-top:auto;display:flex;justify-content:space-between;font-size:9px;color:#94a3b8;border-top:1px solid #e2e8f0;padding-top:6px}
 </style>`;
 let revStrip='';
 try{const M=REV.T.slice(1).filter(r=>/^\d{2}\/\d{4}$/.test(r[0])),tt=revTot(M),h=REV.T[0],iD=h.findIndex(x=>/^DT dịch vụ/.test(x)),iG=h.findIndex(x=>/^DT gói cước/.test(x)),L=M[M.length-1],Pv=M[M.length-2];
  let FREE=0;try{const D2=REV.D,dh=D2[0],iL=dh.findIndex(x=>/^SL lũy/.test(x));D2.slice(1).forEach(r=>{if(r[0]&&!/^tổng$/i.test(r[0])&&r[1]!==''&&+r[1]===0)FREE+=(+r[iL]||0)})}catch(e){}
  const cell=(t,v,s)=>`<div><div class="a-rl">${t}</div><div class="a-rv">${v}</div><div class="a-rs">${s}</div></div>`;
  revStrip=`<div class="a-c a-rev"><div class="a-h">Sản lượng &amp; doanh thu · T${parseInt(M[0][0])}–T${parseInt(L[0])}/${L[0].slice(3)}${UPTO(L[0])}</div><div class="a-rg">${cell('DT gói cước lũy kế',fm(tt[iG]),'DT dịch vụ '+fm(tt[iD]))}${cell('Sản lượng lũy kế',nf(tt[1])+' gói',(FREE?'Gói miễn phí: '+nf(FREE)+' · ':'')+'Trả sau: '+nf(tt[h.findIndex(x=>/trả sau/i.test(x))]))}${cell('DT gói cước T'+parseInt(L[0]),fm(L[iG]),sgn(pc(L[iG],Pv[iG]))+' so với T'+parseInt(Pv[0]))}${cell('Sản lượng T'+parseInt(L[0]),nf(L[1])+' gói',sgn(pc(L[1],Pv[1]))+' so với T'+parseInt(Pv[0]))}</div></div>`}catch(e){console.error('revStrip',e)}
 let a4Charts='';
 try{const F='Be Vietnam Pro,Segoe UI,sans-serif',sh=v=>v>=1e9?(v/1e9).toFixed(1).replace('.',',')+' tỷ':v>=1e6?Math.round(v/1e6)+' tr':v>=1e3?(v/1e3).toFixed(v>=1e4?0:1).replace('.',',')+'k':String(Math.round(v));
  const nice=m=>{if(m<=0)return 1;const e=Math.pow(10,Math.floor(Math.log10(m))),f=m/e;return (f<=1?1:f<=2?2:f<=2.5?2.5:f<=5?5:10)*e};
  const W=352,H=(()=>{try{return tbSum()?165:225}catch(e){return 225}})(),L=34,Rr=6,Tp=12,B=22,pw=W-L-Rr,ph=H-Tp-B;
  const grid=mx=>[0,.5,1].map(t=>{const y=Tp+ph-ph*t;return `<line x1="${L}" x2="${W-Rr}" y1="${y}" y2="${y}" stroke="${t?'#eef2f7':'#cbd5e1'}" stroke-width="1"/><text x="${L-4}" y="${y+3}" text-anchor="end" font-size="8.5" fill="#94a3b8" font-family="${F}">${sh(mx*t)}</text>`}).join('');
  const bar=(x,y,w,h,c)=>h<=0?'':`<path d="M${x},${y+h}V${y+Math.min(3,h)}Q${x},${y} ${x+Math.min(3,w/2)},${y}H${x+w-Math.min(3,w/2)}Q${x+w},${y} ${x+w},${y+Math.min(3,h)}V${y+h}Z" fill="${c}"/>`;
  const vbars=(labs,series,cols,every)=>{const mx=nice(Math.max(1,...series.flat()));const n=labs.length,gw=pw/n,k=series.length,bw=Math.max(2,Math.min(14,(gw-3)/k-1));let g=grid(mx);
   labs.forEach((lb,i)=>{const x0=L+gw*i+(gw-(bw*k+(k-1)*1.5))/2;series.forEach((sr,j)=>{const h=ph*(sr[i]||0)/mx;g+=bar(x0+j*(bw+1.5),Tp+ph-h,bw,h,cols[j])});
    if(!every||i%every===0||i===n-1)g+=`<text x="${L+gw*i+gw/2}" y="${H-B+12}" text-anchor="middle" font-size="8.5" fill="#64748b" font-family="${F}">${lb}</text>`});
   const li=n-1,lv=series[0][li]||0;g+=`<text x="${L+gw*li+gw/2}" y="${Tp+ph-ph*lv/mx-3}" text-anchor="middle" font-size="8.5" font-weight="700" fill="#334155" font-family="${F}">${sh(lv)}</text>`;
   return `<svg width="100%" viewBox="0 0 ${W} ${H}" style="display:block">${g}</svg>`};
  const lg=(c,t)=>`<span style="display:inline-flex;align-items:center;gap:4px;margin-left:8px;font-weight:600;text-transform:none;letter-spacing:0;color:#475569"><i style="width:8px;height:8px;border-radius:2px;background:${c};display:inline-block;padding:0"></i>${t}</span>`;
  const h=REV.T[0],iD=h.findIndex(x=>/^DT dịch vụ/.test(x)),iG=h.findIndex(x=>/^DT gói cước/.test(x)),M=REV.T.slice(1).filter(r=>/^\d{2}\/\d{4}$/.test(r[0]));
  const ml=M.map(r=>'T'+parseInt(r[0])),c1='#2563eb',c2='#f59e0b',c3='#7c3aed',c4='#0891b2';
  const ch1=`<div class="a-c"><div class="a-h" style="justify-content:flex-start">Doanh thu theo tháng${lg(c1,'Gói cước')}${lg(c2,'Dịch vụ')}</div>${vbars(ml,[M.map(r=>+r[iG]||0),M.map(r=>+r[iD]||0)],[c1,c2])}</div>`;
  const ch2=`<div class="a-c"><div class="a-h">Sản lượng theo tháng (gói)</div>${vbars(ml,[M.map(r=>+r[1]||0)],[c3])}</div>`;
  const DY0=(REV.DY||[]).slice(1).filter(r=>/^\d{2}\/\d{2}\/\d{4}$/.test(String(r[0]))),has=new Set(DY0.map(r=>String(r[0])));
  const DY=window.DR_NODX?DY0:DY0.concat((REV.DX||[]).filter(r=>!has.has(String(r[0])))),ky=d=>d.slice(6)+d.slice(3,5)+d.slice(0,2);
  const last=DY.map(r=>String(r[0])).sort((x,y)=>ky(x)<ky(y)?1:-1)[0];let ch3='';
  if(last){const mo=last.slice(3),agg={},nd=+last.slice(0,2);DY.forEach(r=>{const d=String(r[0]);if(d.slice(3)!==mo)return;const a=agg[d]||(agg[d]={sl:0,dt:0});a.sl+=+r[2]||0;a.dt+=+r[3]||0});
   const ds=[...Array(nd)].map((_,i)=>pad(i+1)+'/'+mo);
   ch3=`<div class="a-c"><div class="a-h" style="justify-content:flex-start">Sản lượng theo ngày T${parseInt(mo)} (đến ${last.slice(0,5)})${lg(c4,'Gói')}</div>${vbars(ds.map(d=>d.slice(0,2)),[ds.map(d=>(agg[d]||{}).sl||0)],[c4],nd>16?3:1)}</div>`}
  const D2=REV.D,dh=D2[0],iL=dh.findIndex(x=>/^SL lũy/.test(x)),pk=D2.slice(1).filter(r=>r[0]&&!/^tổng$/i.test(r[0])).map(r=>({n:SNM(r[0]),v:+r[iL]||0})).filter(x=>x.v>0).sort((a,b)=>b.v-a.v).slice(0,7);
  const pm=Math.max(1,...pk.map(x=>x.v)),tot=pk.reduce((a,x)=>a+x.v,0);
  const ch4=`<div class="a-c"><div class="a-h">Sản lượng lũy kế theo gói</div>${pk.map(x=>`<div style="display:grid;grid-template-columns:86px 1fr 74px;gap:6px;align-items:center;margin:9px 0;font-size:10.5px"><span style="font-weight:600">${esc(x.n)}</span><div class="a-bar" style="margin:0;height:8px"><div style="width:${Math.max(1,x.v/pm*100)}%;background:${c3}"></div></div><span style="text-align:right;color:#334155"><b>${nf(x.v)}</b> <span style="color:#94a3b8">${Math.round(x.v/(tot||1)*100)}%</span></span></div>`).join('')}</div>`;
  a4Charts=`<div class="a-2" style="grid-template-columns:1fr 1fr">${ch1}${ch2}</div><div class="a-2" style="grid-template-columns:1fr 1fr">${ch3||'<div></div>'}${ch4}</div>`}catch(e){console.error('a4Charts',e)}
 let tbStrip='';
 try{const a=tbSum();if(a){const th='padding:3px 6px;text-align:right;font-size:9px;text-transform:uppercase;letter-spacing:.03em;color:#065f46;background:#ecfdf5;border-bottom:1px solid #a7f3d0',td='padding:3px 6px;text-align:right;border-bottom:1px solid #f1f5f9;font-size:10.3px';
  const row=(lb,x,b)=>`<tr style="${b?'font-weight:800;background:#f5f3ff;color:#4c1d95':''}"><td style="${td};text-align:left;font-weight:${b?800:600}">${esc(lb)}</td><td style="${td}">${nf(x.cuoi)}</td><td style="${td}">${nf(x.ptm)}</td><td style="${td}">${tbP(x.rgh)}</td><td style="${td}">${tbP(x.roi)}</td><td style="${td}">${tbP(x.r7)}</td><td style="${td}">${tbP(x.r30)}</td><td style="${td}">${nf(x.mau)}</td><td style="${td}">${tbP(x.rmau)}</td></tr>`;
  tbStrip=`<div class="a-c" style="border-top:3px solid #10b981"><div class="a-h" style="color:#065f46">Tình trạng thuê bao · tháng ${a.m}${a.partial?' (đến nay)':''}</div><table style="width:100%;border-collapse:collapse"><tr><th style="${th};text-align:left">Nhóm gói</th><th style="${th}">TB active</th><th style="${th}">PTM</th><th style="${th}">Gia hạn</th><th style="${th}">Rời gói</th><th style="${th}">Hủy PTM 7N</th><th style="${th}">Hủy PTM 30N</th><th style="${th}">MAU</th><th style="${th}">Tỷ lệ MAU</th></tr>${a.groups.map(g=>row(g.g,g)).join('')}${row('Tổng',a,1)}</table></div>`}}catch(e){console.error('tbStrip',e)}
 const html=css+`<div class="a-pg">
 <div class="a-hd"><div class="a-lg">SDF</div><div><div class="a-ey">Báo cáo tuần · Tiến độ &amp; sản lượng, doanh thu</div><div class="a-tt">VNPT S-Defender</div></div>
  <div class="a-mt"><b>Tuần ${isoWeek(today)}</b> · ${pad(mon.getDate())}–${f2(fri)}/${fri.getFullYear()}<br>${esc(depts.join(', ')||'Ban Sản phẩm')}<br><span class="a-st" style="background:${st[0]};color:${st[1]}">● ${st[2]}</span></div></div>
 <div class="a-kr">${kp('#16a34a','',done.length,'Việc hoàn thành','Tổng: '+n+' đầu việc')}${kp('#2563eb','',act.length,'Đang triển khai','TB tiến độ: '+avgAct+'%')}${kp('#d97706','',risks.length+late.length,'Rủi ro cần xử lý',risks.length?risks.length+' vướng mắc':late.length?late.length+' trễ hạn':'Không có vướng mắc')}${kp('#7c3aed','',rate+'<small>%</small>','Tỉ lệ hoàn thành',done.length+'/'+n+' đầu việc xong')}</div>
 ${revStrip}
 ${tbStrip}
 <div class="a-2">
  <div class="a-c"><div class="a-h">Trạng thái tổng quan</div><div class="a-dn"><svg width="112" height="112" viewBox="0 0 140 140"><circle cx="70" cy="70" r="${R}" fill="none" stroke="#eaeef5" stroke-width="16"/>${arcs}<text x="70" y="75" text-anchor="middle" font-size="26" font-weight="800" fill="#0f172a" font-family="Be Vietnam Pro,sans-serif">${rate}%</text><text x="70" y="92" text-anchor="middle" font-size="10" fill="#64748b" font-family="Be Vietnam Pro,sans-serif">hoàn thành</text></svg><div class="a-lgd">${sts.map(x=>`<div><i style="background:${SC[x.s]}"></i>${x.s}: <b>${x.v}</b></div>`).join('')}</div></div></div>
  <div class="a-c"><div class="a-h">Tiến độ theo người phụ trách</div>${od.map((x,i)=>`<div class="a-ob"><div class="t">${esc(x.o)}<span>${x.n} đầu việc · TB ${x.a}%</span></div><div class="a-bar"><div style="width:${x.a}%;background:${oc[i%5]}"></div></div></div>`).join('')}<div class="a-rk"><b>Vướng mắc / rủi ro:</b> ${risks.length?risks.map(t=>esc(t.issue)).join('; '):'Không có vướng mắc tuần này.'}</div></div>
 </div>
 ${a4Charts}
 <div class="a-ft"><span>Cập nhật ${esc(D.updated)}</span><span>Người lập: ${esc(owners.join(', '))}</span></div>
 </div>`;
 const host=document.createElement('div');host.style.cssText='position:fixed;left:-10000px;top:0;width:794px;z-index:-1';host.innerHTML=html;document.body.appendChild(host);
 const pg=host.querySelector('.a-pg');let fs=12.5;while(fs>8&&pg.scrollHeight>pg.clientHeight+1){fs-=.25;pg.style.setProperty('--fs',fs+'px')}
 return{firstChild:pg,remove:()=>host.remove()};
}
function tt(label){return{backgroundColor:'#1e293b',titleColor:'#94a3b8',bodyColor:'#f8fafc',padding:10,callbacks:{label}}}
const lt=(h,k)=>{h=h.replace('#','');const n=[0,2,4].map(i=>parseInt(h.substr(i,2),16)).map(v=>Math.round(v+(255-v)*k));return 'rgb('+n.join(',')+')'};
function grad(col,hz){return c=>{const a=c.chart.chartArea;if(!a||typeof col!=='string'||col[0]!=='#')return col;const g=hz?c.chart.ctx.createLinearGradient(a.left,0,a.right,0):c.chart.ctx.createLinearGradient(0,a.bottom,0,a.top);g.addColorStop(0,lt(col,hz?.3:.38));g.addColorStop(hz?.3:.55,col);g.addColorStop(1,col);return g}}
const SHADOW={id:'sdfShadow',beforeDatasetsDraw(ch){const x=ch.ctx,st=ch.config.options.scales&&ch.config.options.scales.x&&ch.config.options.scales.x.stacked;x.save();x.shadowColor=st?'rgba(15,23,42,.10)':'rgba(15,23,42,.20)';x.shadowBlur=st?5:10;x.shadowOffsetY=st?2:4},afterDatasetsDraw(ch){ch.ctx.restore()}};
const MEDAL={id:'sdfMedal',afterDatasetsDraw(ch){const m=ch.getDatasetMeta(0),v=ch.data.datasets[0].data;if(!m||!m.data)return;
 const rk=v.map((x,i)=>[+x||0,i]).sort((a,b)=>b[0]-a[0]).slice(0,3).map(x=>x[1]);
 const P=[['#fff7cc','#fbbf24','#b45309','#2563eb'],['#ffffff','#cbd5e1','#64748b','#dc2626'],['#ffe4c7','#e08a3c','#8a4513','#16a34a']],x=ch.ctx;
 rk.forEach((i,k)=>{const b=m.data[i];if(!b||!(v[i]>0))return;const r=Math.max(10,Math.min(13,(b.height||18)*.65)),cx=b.x+r+7,cy=b.y,c=P[k];
  x.save();x.lineJoin='round';
  // ribbon
  x.fillStyle=c[3];x.globalAlpha=.9;x.beginPath();x.moveTo(cx-r*.75,cy-r*.2);x.lineTo(cx-r*.15,cy-r*.2);x.lineTo(cx-r*.55,cy-r*1.55);x.lineTo(cx-r*1.05,cy-r*1.35);x.closePath();x.fill();
  x.beginPath();x.moveTo(cx+r*.75,cy-r*.2);x.lineTo(cx+r*.15,cy-r*.2);x.lineTo(cx+r*.55,cy-r*1.55);x.lineTo(cx+r*1.05,cy-r*1.35);x.closePath();x.fill();x.globalAlpha=1;
  // disc
  x.shadowColor='rgba(15,23,42,.3)';x.shadowBlur=6;x.shadowOffsetY=2;
  const g=x.createRadialGradient(cx-r*.35,cy-r*.4,r*.1,cx,cy,r);g.addColorStop(0,c[0]);g.addColorStop(.55,c[1]);g.addColorStop(1,c[2]);
  x.fillStyle=g;x.beginPath();x.arc(cx,cy,r,0,Math.PI*2);x.fill();x.shadowColor='transparent';
  x.strokeStyle='#fff';x.lineWidth=1.6;x.stroke();x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=1;x.beginPath();x.arc(cx,cy,r*.68,0,Math.PI*2);x.stroke();
  x.fillStyle='#fff';x.font='800 '+Math.round(r*1.05)+'px '+Chart.defaults.font.family;x.textAlign='center';x.textBaseline='middle';x.shadowColor=c[2];x.shadowBlur=2;x.fillText(String(k+1),cx,cy+.5);
  x.restore()})}};
function draw(id,cfg){if(typeof Chart==='undefined')return;
 if(!draw.ok){draw.ok=1;Chart.register(SHADOW);const f=getComputedStyle(document.body).fontFamily;Chart.defaults.font.family=f;Chart.defaults.color='#475569';
  Object.assign(Chart.defaults.plugins.tooltip,{cornerRadius:8,boxPadding:4,caretSize:6,titleFont:{weight:'600',family:f},bodyFont:{weight:'600',family:f}});
  Chart.defaults.plugins.legend.labels.usePointStyle=true;Chart.defaults.plugins.legend.labels.pointStyle='rectRounded';Chart.defaults.plugins.legend.labels.padding=14}
 cfg.options=cfg.options||{};cfg.options.devicePixelRatio=Math.max(2,window.devicePixelRatio||1);
 if(cfg.type==='bar'){const hz=cfg.options.indexAxis==='y';cfg.data.datasets.forEach(d=>{const b=d.backgroundColor;d.hoverBackgroundColor=Array.isArray(b)?b:b;d.backgroundColor=Array.isArray(b)?b.map(x=>grad(x,hz)).map((fn,i)=>fn):grad(b,hz);if(Array.isArray(b))d.backgroundColor=c=>grad(b[c.dataIndex%b.length],hz)(c);d.borderWidth=0})
  const sc=cfg.options.scales||{};Object.values(sc).forEach(a=>{a.border={display:false};if(a.grid&&a.grid.display!==false)a.grid.color='rgba(148,163,184,.18)'})}
 if(cfg.type==='doughnut')cfg.data.datasets.forEach(d=>{d.borderColor='#fff';d.borderWidth=3;d.hoverOffset=8;d.borderRadius=4});
 if(id==='rv-t'||id==='rv-p'){cfg.plugins=[MEDAL];const xs=cfg.options.scales.x;xs.grace='9%';cfg.options.layout={padding:{right:8,top:6}}}
 if(CH[id])CH[id].destroy();CH[id]=new Chart($(id).getContext('2d'),cfg)}
function toImgs(){Object.keys(CH).forEach(id=>{const c=$(id);if(!c||c.parentNode.querySelector('.print-img'))return;const im=new Image();im.className='print-img';im.src=CH[id].toBase64Image();c.parentNode.appendChild(im)})}
function rmImgs(){document.querySelectorAll('.print-img').forEach(x=>x.remove())}
window.addEventListener('beforeprint',toImgs);window.addEventListener('afterprint',rmImgs);
$('tgd').onclick=()=>{const b=$('dbody'),o=b.hidden;b.hidden=!o;$('tgd').textContent=o?'Ẩn':'Hiện';$('tgd').setAttribute('aria-expanded',o)};

function loadH2C(){return window.html2canvas?Promise.resolve():new Promise((ok,no)=>{const s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';s.onload=ok;s.onerror=()=>no(new Error('load'));document.head.appendChild(s)})}
const jm=$('jmenu'),jb=$('jpg');
jb.onclick=e=>{e.stopPropagation();jm.hidden=!jm.hidden;jb.setAttribute('aria-expanded',String(!jm.hidden))};
document.addEventListener('click',e=>{if(!jm.hidden&&!e.target.closest('.jwrap')){jm.hidden=true}});
$('tab-wk').onclick=e=>{e.preventDefault();const b=document.querySelector('#jmenu [data-g="a4"]');if(b)b.click()};
const GN={'a4':'bao-cao-A4','g-rv':'doanh-thu','g-ov':'tong-quan','g-pr':'tien-do','g-dt':'danh-muc','all':'toan-bo'};
jm.onclick=async e=>{const bt=e.target.closest('button[data-g]');if(!bt)return;const g=bt.dataset.g;jm.hidden=true;
 const lb=jb.querySelector('span'),old=lb.textContent,db=$('dbody'),was=db.hidden;
 jb.disabled=true;lb.textContent='Đang tạo ảnh…';
 if(g==='a4'){try{await loadH2C();const host=buildA4(),el=host.firstChild;await new Promise(r=>setTimeout(r,200));
  const cv=await html2canvas(el,{scale:3,backgroundColor:'#ffffff',useCORS:true,logging:false,width:794,height:1123,windowWidth:794});host.remove();
  const d=new Date(),a=document.createElement('a');a.download='SDF-bao-cao-tuan-'+d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())+'.jpg';a.href=cv.toDataURL('image/jpeg',.95);document.body.appendChild(a);a.click();a.remove()}
  catch(err){alert('Không tạo được ảnh, vui lòng thử lại.')}jb.disabled=false;lb.textContent=old;return}
 let el=g==='all'?document.querySelector('.page'):$(g),pp,ph=null,wasC=[];const rvk=$('rvk');
 const rs=()=>{document.documentElement.classList.remove('noanim');if(ph){ph.parentNode.insertBefore(rvk,ph);ph.remove();ph=null}wasC.forEach(c=>c.classList.add('collapsed'));wasC=[];resizeCharts()};
 try{await loadH2C();if(g==='g-dt'||g==='all')db.hidden=false;
  if(g==='g-rv'){ph=document.createComment('');rvk.parentNode.insertBefore(ph,rvk);el.insertBefore(rvk,el.firstChild)}
  document.documentElement.classList.add('noanim');wasC=[...document.querySelectorAll('.card.collapsed')];wasC.forEach(c=>c.classList.remove('collapsed'));resizeCharts();
  pp=el.style.cssText;el.style.padding='20px';el.style.background='#eef2f7';await new Promise(r=>setTimeout(r,300));
  const cv=await html2canvas(el,{scale:Math.min(2,Math.max(1,2000/el.scrollWidth)),backgroundColor:'#eef2f7',useCORS:true,logging:false,ignoreElements:n=>n.classList&&(n.classList.contains('pdfbtn')||n.classList.contains('jwrap')||n.classList.contains('noexp')||n.classList.contains('cbtn')||n.classList.contains('msel')||n.classList.contains('tgbtn')||n.classList.contains('ov'))});
  const d=new Date(),a=document.createElement('a');a.download='SDF-'+GN[g]+'-'+d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())+'.jpg';
  el.style.cssText=pp;rs();a.href=cv.toDataURL('image/jpeg',.92);document.body.appendChild(a);a.click();a.remove()
 }catch(err){if(pp!==undefined)el.style.cssText=pp;rs();alert('Không tạo được ảnh, vui lòng thử lại.')}
 db.hidden=was;jb.disabled=false;lb.textContent=old};
function loadJS(src,chk){return chk()?Promise.resolve():new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=()=>no(new Error('load'));document.head.appendChild(s)})}
$('pdf').onclick=async()=>{const b=$('pdf'),lb=b.querySelector('span')||b,old=b.innerHTML;b.disabled=true;b.textContent='Đang tạo PDF…';
 try{await loadH2C();await loadJS('https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js',()=>window.jspdf);
  const host=buildA4(),el=host.firstChild;await new Promise(r=>setTimeout(r,200));
  const cv=await html2canvas(el,{scale:3,backgroundColor:'#ffffff',useCORS:true,logging:false,width:794,height:1123,windowWidth:794});host.remove();
  const pdf=new window.jspdf.jsPDF({orientation:'portrait',unit:'mm',format:'a4',compress:true});
  pdf.addImage(cv.toDataURL('image/jpeg',.95),'JPEG',0,0,210,297);
  pdf.setProperties({title:'Báo cáo tiến độ VNPT S-Defender'});
  const d=new Date();pdf.save('SDF-bao-cao-A4-'+d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())+'.pdf')
 }catch(e){alert('Không tạo được PDF, vui lòng thử lại.')}
 b.disabled=false;b.innerHTML=old};
const CFG={SHEET_CSV:"https://docs.google.com/spreadsheets/d/1k5snpTpM2oBhgFpBUCNR3eMuyyVfNMxFkv6vLf7oSn8/gviz/tq?tqx=out:csv&gid=0",POLL_MS:5000,REV_MS:20000,VER_MS:10000};
function csvParse(t){const rows=[];let r=[],c='',q=false;for(let i=0;i<t.length;i++){const ch=t[i];
 if(q){if(ch==='"'){if(t[i+1]==='"'){c+='"';i++}else q=false}else c+=ch}
 else if(ch==='"')q=true;else if(ch===','){r.push(c);c=''}
 else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&t[i+1]==='\n')i++;r.push(c);rows.push(r);r=[];c=''}else c+=ch}
 if(c||r.length){r.push(c);rows.push(r)}return rows}
function fromCSV(text){const rows=csvParse(text),h=rows.findIndex(r=>/(^|\s)STT$/.test((r[0]||'').trim())||/Tên đầu việc$/.test((r[1]||'').trim()));if(h<0)throw new Error('csv');
 const one=x=>(x||'').trim().replace(/\s*\n\s*/g,' · ');
 const tasks=rows.slice(h+1).filter(r=>(r[1]||'').trim()&&!(r[1]||'').trim().startsWith('[')&&(r[0]||'').trim().toLowerCase()!=='x').map(r=>{const p=parseFloat((r[5]||'').replace('%','').replace(',','.'));
  return{name:one(r[1]),owner:(r[2]||'').trim().replace(/\s*\n\s*/g,', '),dept:(r[3]||'').trim(),status:(r[4]||'').trim(),progress:isNaN(p)?null:p,start:(r[6]||'').trim(),deadline:(r[7]||'').trim(),output:one(r[8]),issue:one(r[9])}});
 return{project:D.project,updated:new Date().toLocaleString('vi-VN'),tasks}}
let HAVE=false;
function updSync(){const e=$('p-sync-t');if(e)e.textContent='Đồng bộ dữ liệu nguồn · '+new Date().toLocaleTimeString('vi-VN',{hour:'2-digit',minute:'2-digit',second:'2-digit'})}
async function fetchData(){
 if(CFG.SHEET_CSV){try{const u=CFG.SHEET_CSV+(CFG.SHEET_CSV.includes('?')?'&':'?')+'t='+Date.now();const r=await fetch(u,{cache:'no-store'});if(r.ok){const d=fromCSV(await r.text());HAVE=true;updSync();return d}}catch(e){}}
 if(HAVE)throw new Error('offline');
 const r=await fetch('data.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)throw new Error('data');return r.json()}


const KI={
 ok:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 11-5.93-9.14"/><path d="M22 4L12 14.01l-3-3"/></svg>',
 run:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 11-6.2-8.55"/><path d="M21 3v6h-6"/></svg>',
 warn:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 9v4m0 4h.01M10.3 3.9L1.8 18a2 2 0 001.7 3h17a2 2 0 001.7-3L13.7 3.9a2 2 0 00-3.4 0z"/></svg>',
 shield:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>',
 pie:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21.21 15.89A10 10 0 118 2.83"/><path d="M22 12A10 10 0 0012 2v10z"/></svg>',
 cash:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 12h.01M18 12h.01"/></svg>',
 box:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 00-1-1.73l-7-4a2 2 0 00-2 0l-7 4A2 2 0 003 8v8a2 2 0 001 1.73l7 4a2 2 0 002 0l7-4A2 2 0 0021 16z"/><path d="M3.27 6.96L12 12.01l8.73-5.05M12 22.08V12"/></svg>',
 up:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M23 6l-9.5 9.5-5-5L1 18"/><path d="M17 6h6v6"/></svg>',
 down:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M23 18l-9.5-9.5-5 5L1 6"/><path d="M17 18h6v-6"/></svg>',
 bars:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18 20V10M12 20V4M6 20v-6"/></svg>'};
const KC={teal:['#0d9488','#f0fdfa','#2dd4bf','#0d9488'],pink:['#db2777','#fdf2f8','#f472b6','#db2777'],green:['#16a34a','#ecfdf5','#34d399','#16a34a'],blue:['#2563eb','#eff6ff','#60a5fa','#2563eb'],amber:['#d97706','#fffbeb','#fbbf24','#d97706'],purple:['#7c3aed','#f5f3ff','#a78bfa','#7c3aed'],orange:['#ea580c','#fff7ed','#fb923c','#ea580c'],red:['#dc2626','#fef2f2','#f87171','#dc2626'],teal:['#0d9488','#f0fdfa','#2dd4bf','#0d9488'],cyan:['#0891b2','#ecfeff','#22d3ee','#0891b2'],indigo:['#4f46e5','#eef2ff','#818cf8','#4f46e5'],pink:['#db2777','#fdf2f8','#f472b6','#db2777']};
function sparkSVG(v){const w=92,h=36,p=4,mx=Math.max(...v)||1,mn=Math.min(...v,0),pts=v.map((y,i)=>[p+i*(w-2*p)/Math.max(1,v.length-1),h-p-(y-mn)/(mx-mn||1)*(h-2*p)]);
 const d=pts.map((q,i)=>(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' '),len=Math.round(pts.reduce((a,q,i)=>i?a+Math.hypot(q[0]-pts[i-1][0],q[1]-pts[i-1][1]):0,0))+4,l=pts[pts.length-1];
 return `<svg class="spark" width="92" height="36" viewBox="0 0 ${w} ${h}" style="--len:${len}" aria-hidden="true"><path class="ar" d="${d} L${l[0].toFixed(1)} ${h} L${pts[0][0].toFixed(1)} ${h} Z"/><path class="ln" d="${d}"/><circle cx="${l[0].toFixed(1)}" cy="${l[1].toFixed(1)}" r="3"/></svg>`}
function ringSVG(pct){const r=18,c=2*Math.PI*r;return `<svg class="ring" width="46" height="46" viewBox="0 0 46 46" aria-hidden="true"><circle class="bg" cx="23" cy="23" r="${r}" fill="none" stroke-width="5"/><circle class="fg" cx="23" cy="23" r="${r}" fill="none" stroke-width="5" stroke-linecap="round" transform="rotate(-90 23 23)" stroke-dasharray="${c.toFixed(1)}" stroke-dashoffset="${c.toFixed(1)}" data-off="${(c*(1-Math.min(100,pct)/100)).toFixed(1)}"/></svg>`}
function tile(o,i){const c=KC[o.c],h=c[0].slice(1),rgb=[0,2,4].map(k=>parseInt(h.substr(k,2),16)).join(','),al=x=>`rgba(${rgb},${x})`;return `<div class="k2" style="--c20:${al(.2)};--c22:${al(.22)};--c14:${al(.14)};--c35:${al(.35)};--c16:${al(.16)};--c15:${al(.15)};--a:${c[0]};--t:${c[1]};--g1:${c[2]};--g2:${c[3]};--d:${i}"><div class="k2-ic ${o.anim||''}">${o.icon}</div><div class="k2-main"><div class="k2-num" data-to="${o.to}" data-kind="${o.kind}">${o.kind==='raw'?o.to:'0'}</div><div class="k2-label">${o.label}</div></div><div class="k2-side">${o.side||''}</div><div class="k2-sub">${o.sub}</div></div>`}
function chipH(v,ic){return `<span class="chip ${v>=0?'up':'dn'}">${v>=0?KI.up:KI.down}${sgn(v).replace(/^[+−]/,'')}</span>`}
const KF={int:v=>nf(v),money:v=>fm(v),pct:v=>Math.round(v)+'<small>%</small>',raw:v=>v,p1:v=>v.toFixed(1).replace('.',',')+'<small>%</small>'};
function animateTiles(root){const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
 root.querySelectorAll('.k2-num[data-to]').forEach(el=>{const to=+el.dataset.to,f=KF[el.dataset.kind]||KF.int;if(el.dataset.kind==='raw'){el.innerHTML=el.dataset.to;return}if(el.dataset.kind==='raw'||rm||!isFinite(to)){el.innerHTML=f(to);return}
  const d=(parseFloat(getComputedStyle(el.closest('.k2')).getPropertyValue('--d'))||0)*80,t0=performance.now()+d,dur=1000;cancelAnimationFrame(el._r);
  const step=t=>{const p=Math.min(1,Math.max(0,(t-t0)/dur)),e=1-Math.pow(1-p,3);el.innerHTML=f(to*e);if(p<1)el._r=requestAnimationFrame(step);else el.innerHTML=f(to)};el._r=requestAnimationFrame(step)});
 root.querySelectorAll('.ring .fg').forEach(c=>requestAnimationFrame(()=>requestAnimationFrame(()=>{c.style.strokeDashoffset=c.dataset.off})))}
const MN=m=>'T'+parseInt(m);
function PARTD(){const o={};try{const T=REV.T,h=T[0],j=h.findIndex(x=>/đến ngày/i.test(x));if(j>=0)T.slice(1).forEach(r=>{if(/^\d{2}\/\d{4}$/.test(r[0])&&+r[j]>0)o[r[0]]=+r[j]})}catch(e){}return o}
function UPTO(m){const d=PARTD()[m];return d?' (đến '+String(d).padStart(2,'0')+'/'+String(m).slice(0,2)+')':''}
function MNL(m){const u=UPTO(m);return u?[MN(m),u.trim()]:MN(m)}
const fm=n=>n>=1e9?(n/1e9).toFixed(2).replace('.',',')+' tỷ':n>=1e6?Math.round(n/1e6).toLocaleString('vi-VN')+' triệu':Math.round(n).toLocaleString('vi-VN')+' đ';
const nf=n=>Math.round(n).toLocaleString('vi-VN');
const pc=(a,b)=>b?((a-b)/b*100):0;
const sgn=v=>(v>=0?'+':'−')+Math.abs(v).toFixed(1).replace('.',',')+'%';
const revTot=M=>M[0].map((_,j)=>j?M.reduce((s,r)=>s+(+r[j]||0),0):'Lũy kế');
const TBG=['Gói ngày','Gói tháng','Gói dài kỳ','Add-on'];let TBV='g';
function tbAgg(rows){const a={dau:0,ptm:0,dh:0,gh:0,huy:0,h7:0,h30:0,cuoi:0,mau:0};rows.forEach(x=>{a.dau+=x[3];a.ptm+=x[4];a.dh+=x[5];a.gh+=x[6];a.huy+=x[7];a.h7+=x[8];a.h30+=x[9];a.cuoi+=x[10];a.mau+=x[11]});const b=a.dau+a.ptm;a.rgh=a.dh?a.gh/a.dh:null;a.roi=b?(b-a.cuoi)/b:null;a.r7=a.ptm?a.h7/a.ptm:null;a.r30=a.ptm?a.h30/a.ptm:null;a.rmau=b?a.mau/b:null;return a}
const tbP=v=>v==null?'–':(v*100).toFixed(1).replace('.',',')+'%';
function renderTB(){const T=REV&&REV.TB;const card=$('g-tb');if(!card)return;if(!T||!T.length){card.style.display='none';return}card.style.display='';
 const ms=[...new Set(T.map(x=>x[0]))].sort((a,b)=>a.slice(3)+a.slice(0,2)<b.slice(3)+b.slice(0,2)?-1:1),sel=$('tb-m'),cur=sel.value&&ms.includes(sel.value)?sel.value:ms[ms.length-1];
 sel.innerHTML=ms.slice().reverse().map(m=>`<option value="${m}"${m===cur?' selected':''}>Tháng ${m}</option>`).join('');
 const rows=T.filter(x=>x[0]===cur),tot=tbAgg(rows),now=new Date(),cm=String(now.getMonth()+1).padStart(2,'0')+'/'+now.getFullYear();
 $('tb-note').textContent='· tháng '+cur+(cur===cm?' (chưa hết tháng)':'');
 const trend=ms.map(m=>tbAgg(T.filter(x=>x[0]===m)));
 $('tb-kpis').innerHTML=[
  {c:'teal',icon:KI.box,anim:'ic-bob',to:tot.cuoi,kind:'int',label:'TB active cuối kỳ',sub:'Đầu kỳ '+nf(tot.dau)+' · PTM '+nf(tot.ptm),side:sparkSVG(trend.map(a=>a.cuoi))},
  {c:'green',icon:KI.up,anim:'ic-pop',to:tot.rgh==null?'–':tot.rgh*100,kind:tot.rgh==null?'raw':'p1',label:'Tỷ lệ gia hạn',sub:nf(tot.gh)+' / '+nf(tot.dh)+' lượt đến hạn',side:sparkSVG(trend.map(a=>a.rgh||0))},
  {c:'amber',icon:KI.down,anim:'ic-pop',to:tot.roi==null?'–':tot.roi*100,kind:tot.roi==null?'raw':'p1',label:'Tỷ lệ rời gói',sub:nf(tot.dau+tot.ptm-tot.cuoi)+' TB rời gói trong tháng',side:sparkSVG(trend.map(a=>a.roi||0))},
  {c:'pink',icon:KI.bars,anim:'ic-pop',to:tot.r7==null?'–':tot.r7*100,kind:tot.r7==null?'raw':'p1',label:'Hủy PTM trong 7 ngày',sub:'Trong 30 ngày: '+tbP(tot.r30),side:sparkSVG(trend.map(a=>a.r7||0))}
 ].map(tile).join('');animateTiles($('tb-kpis'));
 const tr=(lb,a,cls)=>`<tr class="${cls||''}"><td>${esc(lb)}</td><td>${nf(a.dau)}</td><td>${nf(a.ptm)}</td><td>${nf(a.cuoi)}</td><td>${tbP(a.rgh)}</td><td>${tbP(a.roi)}</td><td>${tbP(a.r7)}</td><td>${tbP(a.r30)}</td><td>${nf(a.mau)}</td><td>${tbP(a.rmau)}</td></tr>`;
 $('tb-ml').style.display=TBV==='m'?'none':'';$('tb-fl').style.display=TBV==='m'?'':'none';$('tb-c1').textContent=TBV==='m'?'Tháng':'Nhóm / gói';
 if(TBV==='m'){const fs=$('tb-f'),pks=[...new Set(T.map(x=>x[1]))],fv=fs.value||'*';
  fs.innerHTML=`<option value="*">Tất cả gói</option>`+TBG.map(g=>`<option value="g:${esc(g)}">${esc(g)}</option>`).join('')+pks.map(p=>`<option value="p:${esc(p)}">${esc(p)}</option>`).join('');fs.value=fv;if(!fs.value)fs.value='*';
  const v=fs.value,pick=x=>v==='*'||(v[0]==='g'?x[2]===v.slice(2):x[1]===v.slice(2));
  $('tb-body').innerHTML=ms.map(m=>tr('Tháng '+m+(m===cm?' *':''),tbAgg(T.filter(x=>x[0]===m&&pick(x))),m===cm?'cur':'')).join('')+(()=>{const R=T.filter(pick),f=tbAgg(R.filter(x=>x[0]===ms[0])),l=tbAgg(R.filter(x=>x[0]===ms[ms.length-1])),a=tbAgg(R);a.dau=f.dau;a.cuoi=l.cuoi;const b=a.dau+a.ptm;a.roi=b?(b-a.cuoi)/b:null;a.mau=l.mau;a.rmau=null;return tr('Cả giai đoạn ('+ms[0]+' – '+ms[ms.length-1]+')',a,'tot')})();return}
 let h='';TBG.forEach(g=>{const gr=rows.filter(x=>x[2]===g);if(!gr.length)return;h+=tr(g,tbAgg(gr),TBV==='p'?'gh':'');if(TBV==='p')gr.forEach(x=>{h+=tr(x[1],tbAgg([x]),'sub')})});
 $('tb-body').innerHTML=h+tr('Tổng',tot,'tot')}
function tbSum(){const T=REV&&REV.TB;if(!T||!T.length)return null;const ms=[...new Set(T.map(x=>x[0]))].sort((a,b)=>a.slice(3)+a.slice(0,2)<b.slice(3)+b.slice(0,2)?-1:1),m=ms[ms.length-1],now=new Date(),cm=String(now.getMonth()+1).padStart(2,'0')+'/'+now.getFullYear();
 const a=tbAgg(T.filter(x=>x[0]===m));a.m=m;a.partial=m===cm;a.groups=TBG.map(g=>{const r=T.filter(x=>x[0]===m&&x[2]===g);return r.length?Object.assign(tbAgg(r),{g}):null}).filter(Boolean);return a}
function tbInit(){const s=$('tb-m');if(!s||s._i)return;s._i=1;s.onchange=renderTB;$('tb-f').onchange=renderTB;$('tb-v').querySelectorAll('button').forEach(b=>b.onclick=()=>{TBV=b.dataset.v;$('tb-v').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));renderTB()})}
function renderRev(){
 if(!REV||!REV.T||REV.T.length<3)return;
 try{tbInit();renderTB()}catch(e){}
 const M=REV.T.slice(1).filter(r=>/^\d{2}\/\d{4}$/.test(r[0])),tot=revTot(M);
 const last=M[M.length-1],prev=M[M.length-2];
 const iDV=REV.T[0].findIndex(h=>/^DT dịch vụ/.test(h)),iGC=REV.T[0].findIndex(h=>/^DT gói cước/.test(h)),iSL=1,iTS=REV.T[0].findIndex(h=>/trả sau/i.test(h));
 $('rv-range').textContent='Tháng '+M[0][0]+' – '+last[0]+(UPTO(last[0])?' · số liệu T'+parseInt(last[0])+UPTO(last[0]).replace(' (',' ').replace(')',''):'');
 const dg=pc(last[iGC],prev[iGC]),ds=pc(last[iSL],prev[iSL]);
 $('rv-kpis').innerHTML=[
  {c:'blue',icon:KI.cash,anim:'ic-bob',to:tot[iGC],kind:'money',label:'DT gói cước lũy kế',sub:'DT dịch vụ: '+fm(tot[iDV]),side:sparkSVG(M.map(r=>r[iGC]))},
  {c:'green',icon:KI.box,anim:'ic-bob',to:tot[iSL],kind:'int',label:'Sản lượng lũy kế',sub:'Trả sau: '+nf(tot[iTS]),side:sparkSVG(M.map(r=>r[iSL]))},
  {c:'purple',icon:dg>=0?KI.up:KI.down,anim:'ic-pop',to:last[iGC],kind:'money',label:'DT gói cước '+MN(last[0])+UPTO(last[0]),sub:'So với '+MN(prev[0])+': '+fm(prev[iGC]),side:chipH(dg)},
  {c:'orange',icon:KI.bars,anim:'ic-pop',to:last[iSL],kind:'int',label:'Sản lượng '+MN(last[0])+UPTO(last[0]),sub:'So với '+MN(prev[0])+': '+nf(prev[iSL])+' gói',side:chipH(ds)}
 ].map(tile).join('');animateTiles($('rv-kpis'));
 const lab=M.map(r=>MNL(r[0]));
 const ax={y:{beginAtZero:true,grid:{color:'#f1f5f9'},ticks:{color:'#94a3b8',font:{size:11}}},x:{grid:{display:false},ticks:{color:'#475569',font:{size:11},maxRotation:0,autoSkip:false}}};
 const base={responsive:true,maintainAspectRatio:false,animation:{duration:600}};
 draw('rv-m',{type:'bar',data:{labels:lab,datasets:[{label:'DT gói cước',data:M.map(r=>Math.round(r[iGC]/1e6)),backgroundColor:'#3b82f6',borderRadius:5},{label:'DT dịch vụ',data:M.map(r=>Math.round(r[iDV]/1e6)),backgroundColor:'#34d399',borderRadius:5}]},
  options:{...base,plugins:{legend:{position:'bottom',labels:{boxWidth:10,font:{size:11}}},tooltip:tt(c=>' '+c.dataset.label+': '+nf(c.raw)+' triệu')},scales:{...ax,y:{...ax.y,ticks:{...ax.y.ticks,callback:v=>nf(v)}}}}});
 draw('rv-s',{type:'bar',data:{labels:lab,datasets:[{label:'Sản lượng',data:M.map(r=>r[iSL]),backgroundColor:'#8b5cf6',borderRadius:5,maxBarThickness:48}]},
  options:{...base,plugins:{legend:{display:false},tooltip:tt(c=>' '+nf(c.raw)+' gói')},scales:{...ax,y:{...ax.y,ticks:{...ax.y.ticks,callback:v=>nf(v)}}}}});
 renderTop();renderDV();renderDR();renderKN();renderPK();renderPV();
 renderTopDT();
 const G=REV.G.slice(1).filter(r=>r[2]>0).sort((a,b)=>b[2]-a[2]),sum=G.reduce((s,r)=>s+r[2],0),top=G.slice(0,4),oth=sum-top.reduce((s,r)=>s+r[2],0);
 const gd=top.map(r=>({n:r[0],v:r[2]})).concat(oth>0?[{n:'Gói khác',v:oth}]:[]),gc=['#93b9ee','#8fd8bb','#f4c890','#c5b3ef','#cfd8e3'];
 draw('rv-g',{type:'doughnut',data:{labels:gd.map(x=>x.n),datasets:[{data:gd.map(x=>x.v),backgroundColor:gc,borderColor:'#fff',borderWidth:3}]},options:{...base,cutout:'62%',plugins:{legend:{display:false},tooltip:tt(c=>' '+c.label+': '+nf(c.raw)+' gói ('+(c.raw/sum*100).toFixed(1).replace('.',',')+'%)')}}});
 $('rv-gl').innerHTML=gd.map((x,i)=>`<div class="legend-item"><span class="dot" style="background:${gc[i]}"></span>${esc(x.n)} (${(x.v/sum*100).toFixed(1).replace('.',',')}%)</div>`).join('');

}


const FAM=n=>/SDE125/.test(n)?'SDE125':/SCAM99/.test(n)?'SCAM99':/SDE35/.test(n)?'SDE35':/SDE10/.test(n)?'SDE10':'Khác';
let dvSel='all',dvDay='all';
function dyWeeks(m,rows){const y=+m.slice(3),mo=+m.slice(0,2),dow=(new Date(y,mo-1,1).getDay()+6)%7,last=new Date(y,mo,0).getDate(),seen={};rows.forEach(r=>{const d=+String(r[0]).slice(0,2),k=Math.floor((d-1+dow)/7)+1;if(!seen[k]){const a=Math.max(1,(k-1)*7-dow+1),b=Math.min(last,k*7-dow),f=x=>String(x).padStart(2,'0')+'/'+m.slice(0,2);seen[k]={k,a:f(a),b:f(b),da:a,db:b,m}}});return Object.values(seen).sort((x,z)=>x.k-z.k)}
function SNM(n){return String(n||'').trim().replace(/^MI_/i,'').replace(/^VCLOUD_SDEFENDER_/i,'').replace(/_/g,' ')}
function renderDV(){const D2=REV.D;if(!D2||D2.length<3)return;const h=D2[0];
 const sl=h.map((x,i)=>({i,m:(String(x).match(/^SL (\d{2}\/\d{4})$/)||[])[1]})).filter(c=>c.m),dc=h.map((x,i)=>({i,m:(String(x).match(/^DT gói cước (\d{2}\/\d{4})/)||[])[1]})).filter(c=>c.m);
 const rows=D2.slice(1).filter(r=>!/^tổng$/i.test(r[0])&&r[0]);if(!rows.length||!dc.length)return;
 const ps=$('dv-per');if(ps){const ms=dc.map(c=>c.m);if(dvSel!=='all'&&!ms.includes(dvSel))dvSel='all';ps.innerHTML='<option value="all">Lũy kế T'+parseInt(ms[0])+'–T'+parseInt(ms[ms.length-1])+UPTO(ms[ms.length-1])+'</option>'+ms.slice().reverse().map(m=>`<option value="${m}">Tháng ${m}${UPTO(m)}</option>`).join('');ps.value=dvSel}
 const DY=(REV.DY||[]).slice(1).filter(r=>r[0]&&/^\d{2}\/\d{2}\/\d{4}$/.test(String(r[0]))),DYm=dvSel==='all'?[]:DY.filter(r=>String(r[0]).slice(3)===dvSel),hasD=DYm.length>0;
 $('dv-wl').style.display=dvSel==='all'?'none':'';let WLd=[];
 if(dvSel!=='all'){if(hasD){WLd=dyWeeks(dvSel,DYm);const sw=$('dv-wk');sw.innerHTML='<option value="all">Cả tháng</option>'+WLd.map(w=>`<option value="${w.k}">${wkLbl(w)}</option>`).join('');if(!WLd.some(w=>String(w.k)===String(dvWk)))dvWk='all';sw.value=dvWk}else dvWk=fillWk($('dv-wk'),dvSel,dvWk)}else dvWk='all';
 const dsel=$('dv-dy');$('dv-dl').style.display=hasD?'':'none';
 if(hasD){const cw=WLd.find(w=>String(w.k)===String(dvWk)),days=[...new Set(DYm.map(r=>String(r[0])))].filter(d=>!cw||(+d.slice(0,2)>=cw.da&&+d.slice(0,2)<=cw.db)).sort();if(dvDay!=='all'&&!days.includes(dvDay))dvDay='all';dsel.innerHTML='<option value="all">'+(cw?'Cả tuần':'Cả tháng')+'</option>'+days.map(d=>`<option value="${d}">${d.slice(0,5)}</option>`).join('');dsel.value=dvDay}else dvDay='all';
 const dyAgg=(pred)=>{const o={};DY.forEach(r=>{if(!pred(String(r[0])))return;const k=String(r[1]).trim(),a=o[k]||(o[k]={sl:0,dt:0});a.sl+=+r[2]||0;a.dt+=+r[3]||0});return o};
 const iDV=h.findIndex(x=>/^DT dịch vụ lũy/.test(x)),chg=(a,b)=>b?`<span class="${a>=b?'up':'dn'}">${sgn(pc(a,b))}</span>`:'–';
 const sum=(r,cs)=>cs.reduce((a,c)=>a+(+r[c.i]||0),0);let H,V;
 if(dvSel==='all'){const lastC=dc[dc.length-1],prevC=dc[dc.length-2],T=t=>'T'+parseInt(t.m)+UPTO(t.m);
  H=['Dịch vụ','Đơn giá PB (đ)','SL lũy kế','DT gói cước lũy kế','Tỉ trọng','DT gói cước '+T(lastC),prevC?'So với '+T(prevC):'So với tháng trước','DT dịch vụ lũy kế'];
  V=r=>({sl:sum(r,sl),dt:sum(r,dc),a:+r[lastC.i]||0,b:prevC?+r[prevC.i]||0:0,dv:+r[iDV]||0})}
 else if(hasD&&dvDay!=='all'){const ds=[...new Set(DY.map(r=>String(r[0])))].sort((a,b)=>a.slice(6)+a.slice(3,5)+a.slice(0,2)<b.slice(6)+b.slice(3,5)+b.slice(0,2)?-1:1),di=ds.indexOf(dvDay),pd=ds[di-1],cur=dyAgg(d=>d===dvDay),prv=pd?dyAgg(d=>d===pd):{},L=d=>d.slice(0,5);
  H=['Dịch vụ','Đơn giá PB (đ)','SL ngày '+L(dvDay),'DT gói cước ngày '+L(dvDay),'Tỉ trọng',pd?'DT ngày '+L(pd):'Ngày trước','So với ngày trước','DT dịch vụ ngày '+L(dvDay)];
  V=r=>{const k=String(r[0]).trim(),o=cur[k]||{sl:0,dt:0},b=(prv[k]||{dt:0}).dt;return{sl:o.sl,dt:o.dt,a:o.dt,b,dv:Math.round(o.sl*(+r[1]||0))}}}
 else if(hasD&&dvWk!=='all'){const ci=WLd.findIndex(w=>String(w.k)===String(dvWk)),cw=WLd[ci],pw=WLd[ci-1],inW=(d,w)=>d.slice(3)===dvSel&&+d.slice(0,2)>=w.da&&+d.slice(0,2)<=w.db,cur=dyAgg(d=>inW(d,cw)),prv=pw?dyAgg(d=>inW(d,pw)):{},R=w=>w.a+'–'+w.b;
  H=['Dịch vụ','Đơn giá PB (đ)','SL '+R(cw),'DT gói cước '+R(cw),'Tỉ trọng',pw?'DT tuần trước ('+R(pw)+')':'Tuần trước','So với tuần trước','DT dịch vụ '+R(cw)];
  V=r=>{const k=String(r[0]).trim(),o=cur[k]||{sl:0,dt:0},b=(prv[k]||{dt:0}).dt;return{sl:o.sl,dt:o.dt,a:o.dt,b,dv:Math.round(o.sl*(+r[1]||0))}}}
 else if(dvWk!=='all'&&REV.W){const all=wkAll(),ci=all.findIndex(w=>w.m===dvSel&&String(w.k)===String(dvWk)),cw=all[ci],pw=all[ci-1],agg={};
  REV.W.slice(1).forEach(r=>{const id=r[1]+'#'+r[2];if(id!==cw.id&&(!pw||id!==pw.id))return;const o=agg[r[0]]||(agg[r[0]]={sl:0,dt:0,b:0});if(id===cw.id){o.sl+=(+r[7]||0);o.dt+=(+r[8]||0)}else o.b+=(+r[8]||0)});
  const R=w=>w.a+'–'+w.b;H=['Dịch vụ','Đơn giá PB (đ)','SL '+R(cw),'DT gói cước '+R(cw),'Tỉ trọng',pw?'DT tuần trước ('+R(pw)+')':'Tuần trước',pw?'So với tuần trước':'So với tuần trước','DT dịch vụ '+R(cw)];
  V=r=>{const o=agg[r[0]]||{sl:0,dt:0,b:0};return{sl:o.sl,dt:o.dt,a:o.dt,b:o.b,dv:Math.round(o.sl*(+r[1]||0))}}}
 else{const k=dc.findIndex(c=>c.m===dvSel),c=dc[k],p=dc[k-1],sc=sl.find(x=>x.m===dvSel),T=t=>'T'+parseInt(t.m)+UPTO(t.m);
  H=['Dịch vụ','Đơn giá PB (đ)','SL '+T(c),'DT gói cước '+T(c),'Tỉ trọng',p?'DT gói cước '+T(p):'Tháng trước',p?'So với '+T(p):'So với tháng trước','DT dịch vụ '+T(c)];
  V=r=>{const q=sc?+r[sc.i]||0:0;return{sl:q,dt:+r[c.i]||0,a:+r[c.i]||0,b:p?+r[p.i]||0:0,dv:Math.round(q*(+r[1]||0))}}}
 $('dv-head').innerHTML='<tr>'+H.map(x=>`<th>${esc(x)}</th>`).join('')+'</tr>';
 const vs=rows.map(r=>({r,v:V(r)})).sort((a,b)=>b.v.dt-a.v.dt),tot=vs.reduce((a,x)=>a+x.v.dt,0),mx=Math.max(...vs.map(x=>x.v.dt))||1,S=k=>vs.reduce((a,x)=>a+x.v[k],0);
 const monthMode=dvSel!=='all';
 $('dv-body').innerHTML=vs.map(({r,v})=>`<tr><td>${esc(SNM(r[0]))}${+r[1]?'':' <span class="free">Miễn phí</span>'}</td><td>${+r[1]?nf(r[1]):'0'}</td><td>${nf(v.sl)}</td><td>${fm(v.dt)}<span class="bar" style="width:${Math.max(2,v.dt/mx*60)}px"></span></td><td>${tot?(v.dt/tot*100).toFixed(1).replace('.',','):0}%</td><td>${fm(monthMode?v.b:v.a)}</td><td>${chg(v.a,v.b)}</td><td>${fm(v.dv)}</td></tr>`).join('')+
  `<tr class="tot"><td>Tổng</td><td></td><td>${nf(S('sl'))}</td><td>${fm(tot)}</td><td>100%</td><td>${fm(monthMode?S('b'):S('a'))}</td><td>${chg(S('a'),S('b'))}</td><td>${fm(S('dv'))}</td></tr>`;
 const fams=['SDE125','SDE10','SCAM99','SDE35','Khác'],fc={'SDE125':'#8fd8bb','SDE10':'#93b9ee','SCAM99':'#f4c890','SDE35':'#c5b3ef','Khác':'#cfd8e3'};
 draw('rv-d',{type:'bar',data:{labels:dc.map(c=>MNL(c.m)),datasets:fams.map(f=>({label:f,data:dc.map(c=>Math.round(rows.filter(r=>FAM(r[0])===f).reduce((a,r)=>a+(+r[c.i]||0),0)/1e6)),backgroundColor:fc[f],borderRadius:3,borderSkipped:false,stack:'s'})).filter(d=>d.data.some(v=>v>0))},
  options:{responsive:true,maintainAspectRatio:false,animation:{duration:500},plugins:{legend:{position:'bottom',labels:{boxWidth:10,font:{size:11}}},tooltip:{...tt(c=>' '+c.dataset.label+': '+nf(c.raw)+' triệu'),mode:'index'}},
   scales:{x:{stacked:true,grid:{display:false},ticks:{color:'#475569',font:{size:11}}},y:{stacked:true,beginAtZero:true,grid:{color:'#f1f5f9'},ticks:{color:'#94a3b8',font:{size:11},callback:v=>nf(v)}}}}})}
const KG0=['Kênh online','Kênh OB Telesale','Kênh nhân viên','Kênh điểm bán/ĐUQ','Kênh TĐL/chuỗi bán lẻ','Chưa xác định'],KGC={'Chưa xác định':'#94a3b8','Kênh online':'#2563eb','Kênh OB Telesale':'#ea580c','Kênh nhân viên':'#16a34a','Kênh điểm bán/ĐUQ':'#7c3aed','Kênh TĐL/chuỗi bán lẻ':'#db2777'};
const KGX={'Chưa xác định':'KXĐ','Kênh online':'Online','Kênh OB Telesale':'OB','Kênh nhân viên':'NV','Kênh điểm bán/ĐUQ':'ĐB','Kênh TĐL/chuỗi bán lẻ':'TĐL'};
const KGS={'Chưa xác định':'Chưa xác định','Kênh online':'Online','Kênh OB Telesale':'OB Telesale','Kênh nhân viên':'Nhân viên','Kênh điểm bán/ĐUQ':'Điểm bán/ĐUQ','Kênh TĐL/chuỗi bán lẻ':'TĐL/chuỗi'};
const pct=(a,b)=>b?(a/b*100).toFixed(a/b<.01?2:1).replace('.',',')+'%':'0%';
const fmc=v=>{v=+v||0;const a=Math.abs(v);return a>=1e9?(v/1e9).toFixed(2).replace('.',',')+' tỷ':a>=1e7?nf(Math.round(v/1e6))+' tr':(v/1e6).toFixed(a>=1e5?1:2).replace('.',',')+' tr'};
function renderKN(){const S=window.PVK||REV,K=S.K,C=S.C;if(!K||!C||K.length<2||C.length<2)return;
 const kh=K[0],KG=KG0.filter(g=>kh.includes(g)),gi=KG.map(g=>kh.indexOf(g)),di=KG.map(g=>kh.indexOf('DT '+g)),hasD=di.every(i=>i>0),iDTt=kh.findIndex(h=>/^DT gói cước/.test(h)),Mk=K.slice(1).filter(r=>/^\d{2}\/\d{4}$/.test(r[0])),iT=kh.findIndex(h=>/^Tổng SL/.test(h));
 const ch=C[0],iSL=ch.findIndex(h=>/^SL lũy/.test(h)),iDT=ch.findIndex(h=>/^DT lũy/.test(h)),rows=C.slice(1).filter(r=>r[0]&&!/^tổng$/i.test(r[0])&&(+r[iSL]||0)>0).sort((a,b)=>b[iSL]-a[iSL]);
 const totSL=rows.reduce((a,r)=>a+(+r[iSL]||0),0),totDT=rows.reduce((a,r)=>a+(+r[iDT]||0),0);
 $('kn-range').textContent='· '+(Mk.length?'T'+parseInt(Mk[0][0])+' – T'+parseInt(Mk[Mk.length-1][0])+'/'+Mk[Mk.length-1][0].slice(3):'');
 $('kn-grp').style.gridTemplateColumns=innerWidth>1100?'repeat('+KG.length+',minmax(0,1fr))':'';$('kn-grp').innerHTML=KG.map(g=>{const sl=rows.filter(r=>r[1]===g).reduce((a,r)=>a+(+r[iSL]||0),0),dt=rows.filter(r=>r[1]===g).reduce((a,r)=>a+(+r[iDT]||0),0),w=totSL?sl/totSL*100:0;
  const h=KGC[g],rgb=[1,3,5].map(i=>parseInt(h.substr(i,2),16)).join(',');return `<div class="kg" style="--g:${h};--gr:${rgb}"><div class="n"><i></i>${esc(KGS[g])}</div>${knMet==='dt'?`<div class="v">${fm(dt)}<small>${pct(dt,totDT)}</small></div><div class="d">SL ${nf(sl)} · ${pct(sl,totSL)} SL</div>`:`<div class="v">${nf(sl)}<small>${pct(sl,totSL)}</small></div><div class="d">DT ${fm(dt)} · ${pct(dt,totDT)} DT</div>`}<div class="b"><span style="width:${knMet==='dt'?Math.max(totDT?dt/totDT*100:0,dt?1.5:0):Math.max(w,sl?1.5:0)}%"></span></div></div>`}).join('');
 const DTM=knMet==='dt';$('kn-tt').textContent=DTM?'Doanh thu':'Sản lượng';$('kn-s1').textContent=(DTM?'Doanh thu':'Sản lượng')+' lũy kế theo kênh bán';$('kn-s2').textContent=(DTM?'Doanh thu':'Sản lượng')+' theo tháng & nhóm kênh';
 KCI={};rows.forEach(r=>KCH(r));if(DTM)rows.sort((a,b)=>(+b[iDT]||0)-(+a[iDT]||0));const _kc=rows.map(r=>KCH(r)),vix=DTM?iDT:iSL,vtot=DTM?totDT:totSL,vf=DTM?fmc:nf;$('kn-cw').style.height=Math.max(12,rows.length*2.1+3)+'rem';
 draw('rv-k',{type:'bar',data:{labels:rows.map(r=>r[0]),datasets:[{label:DTM?'DT lũy kế':'SL lũy kế',_kc,_vf:vf,data:rows.map(r=>+r[vix]||0),backgroundColor:_kc,borderRadius:8,borderSkipped:false,maxBarThickness:24,barPercentage:.82,categoryPercentage:.9}]},plugins:[KNL],
  options:{responsive:true,maintainAspectRatio:false,animation:{duration:600},indexAxis:'y',layout:{padding:{right:4}},plugins:{legend:{display:false},tooltip:tt(c=>{const r=rows[c.dataIndex];return [' '+r[1],' SL: '+nf(+r[iSL]||0)+' gói ('+pct(+r[iSL]||0,totSL)+')',' DT: '+fm(+r[iDT]||0)+' ('+pct(+r[iDT]||0,totDT)+')']})},
   scales:{x:{beginAtZero:true,grace:innerWidth<640?'70%':'28%',grid:{display:false},ticks:{color:'#94a3b8',font:{size:11},maxRotation:0,maxTicksLimit:innerWidth<640?4:8,callback:v=>DTM?(v>=1e9?(v/1e9).toFixed(1).replace('.',',')+' tỷ':nf(Math.round(v/1e6))+' tr'):nf(v)}},y:{grid:{display:false},ticks:{color:'#334155',font:{size:11,weight:'600'},callback:function(v){const l=this.getLabelForValue(v);const n=innerWidth<640?16:22;return l.length>n?l.slice(0,n-1)+'…':l}}}}}});
 if(DTM){const P2=REV.P2||REV.P||[],ph=P2[0]||[],pM=1,pG=3,pD=ph.findIndex(x=>/^DT/.test(x)),gd={};P2.slice(1).forEach(r=>{const k=r[pM]+'|'+r[pG];gd[k]=(gd[k]||0)+(+r[pD]||0)});
  $('kn-head').innerHTML='<tr><th>Tháng</th>'+KG.map(g=>`<th style="--hc:${KGC[g]}"><span class="dt" style="background:${KGC[g]}"></span><span class="ln">${esc(KGS[g])}</span><span class="sn">${esc(KGX[g])}</span></th>`).join('')+'<th>Tổng</th></tr>';
  const ds=KG.map(()=>0);let dT=0;$('kn-body').innerHTML=Mk.map(r=>{const vs=KG.map(g=>gd[r[0]+'|'+g]||0),t=+r[iDTt]||vs.reduce((a,b)=>a+b,0);vs.forEach((v,i)=>ds[i]+=v);dT+=t;return `<tr><td>${esc(MN(r[0]))}</td>${vs.map(v=>v?`<td>${fmc(v)}</td>`:'<td class="z">0</td>').join('')}<td><b>${fmc(t)}</b></td></tr>`}).join('')+
   `<tr class="tot"><td>Lũy kế</td>${ds.map(v=>`<td>${fmc(v)}</td>`).join('')}<td>${fmc(dT)}</td></tr><tr class="tot kpr"><td><span class="ln">Tỷ trọng</span><span class="sn">Tỷ lệ</span></td>${ds.map(v=>`<td>${pct(v,dT)}</td>`).join('')}<td>100%</td></tr>`;return}
 $('kn-head').innerHTML='<tr><th>Tháng</th>'+KG.map(g=>`<th style="--hc:${KGC[g]}"><span class="dt" style="background:${KGC[g]}"></span><span class="ln">${esc(KGS[g])}</span><span class="sn">${esc(KGX[g])}</span></th>`).join('')+'<th>Tổng</th></tr>';
 const sums=gi.map(i=>Mk.reduce((a,r)=>a+(+r[i]||0),0)),tt2=Mk.reduce((a,r)=>a+(+r[iT]||0),0),dsum=di.map(i=>Mk.reduce((a,r)=>a+(+r[i]||0),0)),dtt=Mk.reduce((a,r)=>a+(+r[iDTt]||0),0);
 const cell=(v,d)=>hasD?(v||d?`<td><b class="sl">${nf(v)}</b><span class="dv">${fmc(d)}</span></td>`:'<td class="z">0</td>'):(v?`<td>${nf(v)}</td>`:'<td class="z">0</td>');
 $('kn-body').innerHTML=Mk.map(r=>`<tr><td>${esc(MN(r[0]))}</td>${gi.map((i,k)=>cell(+r[i]||0,hasD?+r[di[k]]||0:0)).join('')}${hasD?`<td><b class="sl">${nf(+r[iT]||0)}</b><span class="dv">${fmc(+r[iDTt]||0)}</span></td>`:`<td><b>${nf(+r[iT]||0)}</b></td>`}</tr>`).join('')+
  `<tr class="tot"><td>Lũy kế</td>${sums.map((v,k)=>hasD?`<td><b class="sl">${nf(v)}</b><span class="dv">${fmc(dsum[k])}</span></td>`:`<td>${nf(v)}</td>`).join('')}${hasD?`<td><b class="sl">${nf(tt2)}</b><span class="dv">${fmc(dtt)}</span></td>`:`<td>${nf(tt2)}</td>`}</tr><tr class="tot kpr"><td><span class="ln">Tỷ trọng</span><span class="sn">Tỷ lệ</span></td>${sums.map((v,k)=>hasD?`<td><b class="sl">${pct(v,tt2)}</b><span class="dv">${pct(dsum[k],dtt)} DT</span></td>`:`<td>${pct(v,tt2)}</td>`).join('')}<td>100%</td></tr>`;

}
const KCP={'Kênh online':['#2563eb','#0ea5e9','#6366f1','#06b6d4','#3b82f6','#0284c7'],'Kênh OB Telesale':['#ea580c','#f59e0b'],'Kênh nhân viên':['#16a34a','#10b981'],'Kênh điểm bán/ĐUQ':['#7c3aed','#a855f7'],'Kênh TĐL/chuỗi bán lẻ':['#db2777','#f43f5e']};
let KCI={};function KCH(r){const g=r[1],k=g+'|'+r[0];if(!KCI[k]){const n=Object.keys(KCI).filter(x=>x.startsWith(g+'|')).length;KCI[k]=(KCP[g]||['#64748b'])[n%((KCP[g]||[1]).length)]}return KCI[k]}
const KNL={id:'knl',
 beforeDatasetsDraw(ch){const x=ch.ctx,m=ch.getDatasetMeta(0),a=ch.chartArea;x.save();x.fillStyle='rgba(148,163,184,.10)';m.data.forEach(b=>{const h=b.height||18;x.beginPath();x.roundRect(a.left,b.y-h/2,a.right-a.left,h,8);x.fill()});x.restore()},
 afterDatasetsDraw(ch){const x=ch.ctx,m=ch.getDatasetMeta(0),d=ch.data.datasets[0].data,t=d.reduce((a,b)=>a+b,0),R=ch.chartArea.right,bg=ch.data.datasets[0]._kc||[];x.save();x.textBaseline='middle';
 const VF=ch.data.datasets[0]._vf||nf;m.data.forEach((b,i)=>{const v=VF(d[i]),p=pct(d[i],t);x.font='800 11.5px '+Chart.defaults.font.family;const w1=x.measureText(v).width;x.font='700 10.5px '+Chart.defaults.font.family;const w2=x.measureText(p).width;const W=w1+w2+22,H=20;const col=bg[i]||'#2563eb';
  let px=b.x+6,inside=false;if(px+W>R&&b.x-b.base>W+10){px=b.x-W-6;inside=true}
  x.fillStyle=inside?'rgba(255,255,255,.95)':'#fff';x.shadowColor='rgba(15,23,42,.15)';x.shadowBlur=6;x.shadowOffsetY=1;x.beginPath();x.roundRect(px,b.y-H/2,W,H,10);x.fill();x.shadowColor='transparent';
  x.strokeStyle=col;x.globalAlpha=.35;x.lineWidth=1;x.stroke();x.globalAlpha=1;
  x.font='800 11.5px '+Chart.defaults.font.family;x.fillStyle='#0f172a';x.fillText(v,px+8,b.y+.5);
  x.font='700 10.5px '+Chart.defaults.font.family;x.fillStyle=col;x.fillText(p,px+14+w1,b.y+.5)});x.restore()}};

const MK=m=>m.slice(3)+m.slice(0,2);
function wkList(m){const W=REV.W;if(!W||W.length<2)return[];const seen={};W.slice(1).forEach(r=>{if(r[1]===m&&!seen[r[2]])seen[r[2]]={k:+r[2],a:r[3],b:r[4]}});return Object.values(seen).sort((x,y)=>x.k-y.k)}
function wkAll(){const W=REV.W;if(!W||W.length<2)return[];const seen={};W.slice(1).forEach(r=>{const id=r[1]+'#'+r[2];if(!seen[id])seen[id]={m:r[1],k:+r[2],a:r[3],b:r[4],id}});return Object.values(seen).sort((x,y)=>MK(x.m).localeCompare(MK(y.m))||x.k-y.k)}
const wkLbl=w=>'Tuần '+w.k+' ('+w.a+' – '+w.b+')';
function fillWk(sel,m,cur){const L=wkList(m);sel.innerHTML='<option value="all">Cả tháng</option>'+L.map(w=>`<option value="${w.k}">${wkLbl(w)}</option>`).join('');const ok=L.some(w=>String(w.k)===String(cur));sel.value=ok?cur:'all';return ok?cur:'all'}

let pkWk='all',dvWk='all';
let pkSel=null,pkMet='sl',knMet='sl';const KPA={'Kênh online':'#a5c8fb','Kênh OB Telesale':'#fdc59a','Kênh nhân viên':'#a7e8bd','Kênh điểm bán/ĐUQ':'#cdbffb','Kênh TĐL/chuỗi bán lẻ':'#f7b8d6'};const HX=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)).join(',');
function renderPK(){const P=REV.P2||REV.P;if(!P||P.length<2)return;const h=P[0],iP=0,iM=1,iC=2,iG=3,iS=h.findIndex(x=>/^SL$/.test(x)),iD=h.findIndex(x=>/^DT/.test(x));
 const rowsAll=P.slice(1).filter(r=>r[0]&&/^\d{2}\/\d{4}$/.test(r[iM]));if(!rowsAll.length)return;
 const months=[...new Set(rowsAll.map(r=>r[iM]))].sort((a,b)=>(a.slice(3)+a.slice(0,2)).localeCompare(b.slice(3)+b.slice(0,2)));
 const ps=$('pk-p'),opts=['all',...months.slice().reverse()];if(!opts.includes(pkSel))pkSel='all';
 ps.innerHTML='<option value="all">Lũy kế T'+parseInt(months[0])+'–T'+parseInt(months[months.length-1])+'</option>'+months.slice().reverse().map(m=>`<option value="${m}">Tháng ${m}</option>`).join('');ps.value=pkSel;
 const met=pkMet,ix=met==='sl'?iS:iD,f=met==='sl'?nf:fm,KGL=KG0.filter(g=>g!=='Chưa xác định');
 $('pk-wl').style.display=pkSel==='all'?'none':'';if(pkSel!=='all')pkWk=fillWk($('pk-wk'),pkSel,pkWk);else pkWk='all';
 let src=rowsAll,jC=iC,jG=iG,jS=iS,jD=iD;if(pkWk!=='all'&&REV.W){src=REV.W.slice(1).filter(r=>r[1]===pkSel&&String(r[2])===String(pkWk));jC=5;jG=6;jS=7;jD=8}
 const ix2=met==='sl'?jS:jD;
 const agg={},chs={};src.forEach(r=>{if(pkSel!=='all'&&r[iM]!==pkSel)return;const a=agg[r[iP]]||(agg[r[iP]]=KGL.map(()=>0));const gi=KGL.indexOf(r[jG]);if(gi>=0)a[gi]+=(+r[ix2]||0);const c=chs[r[iP]]||(chs[r[iP]]={});c[r[jC]]=(c[r[jC]]||{v:0,g:r[jG]});c[r[jC]].v+=(+r[jS]||0)});
 const LC=p=>/_(6M|12M)$/i.test(String(p).trim()),rows=Object.entries(agg).map(([p,a])=>({p,a,t:a.reduce((x,y)=>x+y,0)})).filter(x=>x.t>0).sort((x,y)=>(LC(x.p)-LC(y.p))||(y.t-x.t));
 {const top=rows[0],nonO=rows.filter(r=>r.t>=20).map(r=>({p:r.p,s:1-r.a[0]/r.t})).sort((a,b)=>b.s-a.s)[0],obT=rows.map(r=>({p:r.p,v:r.a[1]})).sort((a,b)=>b.v-a.v)[0];
  $('pk-ins').innerHTML=(top?`<span>Lớn nhất: <b>${esc(SNM(top.p))}</b> (${pct(top.t,rows.reduce((a,r)=>a+r.t,0))})</span>`:'')+(nonO&&nonO.s>0?`<span>Ngoài online cao nhất: <b>${esc(SNM(nonO.p))}</b> (${pct(nonO.s,1)})</span>`:'')+(obT&&obT.v?`<span>OB Telesale nhiều nhất: <b>${esc(SNM(obT.p))}</b></span>`:'')+`<span>Màu ô đậm = tỷ trọng kênh trong gói cao<span class="sw"></span></span>`}
 $('pk-head').innerHTML='<tr><th>Gói</th>'+KGL.map(g=>`<th style="--hc:${KGC[g]}"><span class="dt" style="background:${KGC[g]}"></span><span class="ln">${esc(KGS[g])}</span><span class="sn">${esc(KGX[g])}</span></th>`).join('')+'<th>Tổng</th><th>Kênh bán chính</th></tr>';
 const T=KGL.map(()=>0);rows.forEach(r=>r.a.forEach((v,i)=>T[i]+=v));const TT=T.reduce((a,b)=>a+b,0);
 $('pk-body').innerHTML=rows.map(r=>{const c=Object.entries(chs[r.p]||{}).sort((a,b)=>b[1].v-a[1].v),cs=c.reduce((a,x)=>a+x[1].v,0),tp=c[0];
  const mix=r.a.map((v,i)=>v?`<i style="width:${v/r.t*100}%;background:${KPA[KGL[i]]}" title="${esc(KGS[KGL[i]])}: ${pct(v,r.t)}"></i>`:'').join('');
  return (LC(r.p)&&!r.__f&&rows.findIndex(x=>LC(x.p))===rows.indexOf(r)?`<tr class="pk-sep"><td colspan="${KGL.length+2}">Gói chu kỳ dài (6M/12M)</td><td></td></tr>`:'')+`<tr class="${LC(r.p)?'lc':'mn'}"><td class="pk-n">${esc(SNM(r.p))}${/^(SCAF|SDRF)$/.test(r.p)?' <span class="free">Miễn phí</span>':''}<span class="mix">${mix}</span></td>`+r.a.map((v,i)=>{if(!v)return '<td class="z">0</td>';const sh=v/r.t,al=(0.03+Math.sqrt(sh)*0.2).toFixed(3),rgb=HX(KGC[KGL[i]]);return `<td class="hc${sh>=.5?' hi':''}" style="background:rgba(${rgb},${al})!important">${f(v)}<span class="p">${pct(v,r.t)}</span></td>`}).join('')+`<td>${f(r.t)}</td><td>${tp&&tp[1].v?`<span class="pill" style="--pc:${KGC[tp[1].g]||'#2563eb'}">${esc(tp[0])}</span><small>${pct(tp[1].v,cs)}</small>`:''}</td></tr>`}).join('');
 $('pk-foot').innerHTML=`<tr class="tot"><td>Tổng</td>${T.map(v=>`<td>${f(v)}</td>`).join('')}<td>${f(TT)}</td><td></td></tr><tr class="tot kpr"><td><span class="ln">Tỷ trọng</span><span class="sn">Tỷ lệ</span></td>${T.map(v=>`<td>${pct(v,TT)}</td>`).join('')}<td>100%</td><td></td></tr>`;
 $('pk-hint').style.display=rows.some(r=>LC(r.p))?'':'none';pkFit()}
function pkFit(){const w=$('pk-wrap');if(!w)return;requestAnimationFrame(()=>{const f2=document.querySelector('#pk-foot tr:last-child');if(f2)w.style.setProperty('--pkf2',f2.offsetHeight+'px');const rs=[...document.querySelectorAll('#pk-body tr.mn')].slice(0,8);if(!rs.length)return;const last=rs[rs.length-1],top=$('pk-head').offsetHeight,h=top+(last.offsetTop+last.offsetHeight-rs[0].offsetTop)+$('pk-foot').offsetHeight+2+(document.querySelector('#pk-body tr.lc')?0:0);if(h>60)w.style.maxHeight=h+'px'})}addEventListener('resize',()=>pkFit());try{new ResizeObserver(()=>pkFit()).observe(document.getElementById('pk-head'))}catch(e){}

const PVN={AGG:'An Giang',BNH:'Bắc Ninh',CBG:'Cao Bằng',CMU:'Cà Mau',CTO:'Cần Thơ',DBN:'Điện Biên',DLC:'Đắk Lắk',DNG:'Đà Nẵng',DNI:'Đồng Nai',DTP:'Đồng Tháp',GLI:'Gia Lai',HCM:'TP. Hồ Chí Minh',HNI:'Hà Nội',HPG:'Hải Phòng',HTH:'Hà Tĩnh',HUE:'Huế',HYN:'Hưng Yên',KHA:'Khánh Hòa',LCI:'Lào Cai',LCU:'Lai Châu',LDG:'Lâm Đồng',LSN:'Lạng Sơn',NAN:'Nghệ An',NBH:'Ninh Bình',PTO:'Phú Thọ',QNH:'Quảng Ninh',QNI:'Quảng Ngãi',QTI:'Quảng Trị',SLA:'Sơn La',THA:'Thanh Hóa',TNH:'Tây Ninh',TNN:'Thái Nguyên',TQG:'Tuyên Quang',VLG:'Vĩnh Long'};
let pvSel='all';function pvFit(){const w=$('pv-wrap');if(!w)return;requestAnimationFrame(()=>{const rs=[...document.querySelectorAll('#pv-body tr')].slice(0,5),h=$('pv-head').offsetHeight+$('pv-foot').offsetHeight+rs.reduce((a,r)=>a+r.offsetHeight,0)+2;if(h>40)w.style.maxHeight=h+'px'})}addEventListener('resize',()=>pvFit());try{new ResizeObserver(()=>pvFit()).observe(document.getElementById('pv-head'))}catch(e){}
function renderPV(){const PP=REV.PP;if(!PP||PP.length<2||!$('pv-body'))return;const h=PP[0],pc0=h.slice(2,-1),FM=['SDE10','SDE125','SCAM99','SDE35','SCA11','SDR28','Khác','MP'],FL={SDE10:'SDE10',SDE125:'SDE125 (+6M/12M)',SCAM99:'SCAM99 (+6M/12M)',SDE35:'SDE35',SCA11:'SCA11',SDR28:'SDR28','Khác':'Khác',MP:'Miễn phí (SCAF+SDRF)'},FS={SDE10:'SDE10',SDE125:'S125',SCAM99:'SCAM',SDE35:'S35',SCA11:'S11',SDR28:'S28','Khác':'Khác',MP:'MP'},FC={SDE10:'#3b82f6',SDE125:'#10b981',SCAM99:'#f59e0b',SDE35:'#8b5cf6',SCA11:'#06b6d4',SDR28:'#94a3b8','Khác':'#cbd5e1',MP:'#ec4899'},PF=pk=>{const k=String(pk).trim();return /^(SCAF|SDRF)$/i.test(k)?'MP':/SCA11/i.test(k)?'SCA11':/SDR28/i.test(k)?'SDR28':FAM(k)};
 const rows=PP.slice(1).filter(r=>r[0]&&/^\d{2}\/\d{4}$/.test(r[1]));const ms=[...new Set(rows.map(r=>r[1]))].sort((a,b)=>MK(a).localeCompare(MK(b)));
 const ps=$('pv-per');if(pvSel!=='all'&&!ms.includes(pvSel))pvSel='all';ps.innerHTML='<option value="all">Lũy kế T'+parseInt(ms[0])+'–T'+parseInt(ms[ms.length-1])+'</option>'+ms.slice().reverse().map(m=>`<option value="${m}">Tháng ${m}</option>`).join('');ps.value=pvSel;
 const agg={};rows.forEach(r=>{if(pvSel!=='all'&&r[1]!==pvSel)return;const a=agg[r[0]]||(agg[r[0]]=FM.map(()=>0));pc0.forEach((pk,k)=>{a[FM.indexOf(PF(pk))]+=(+r[2+k]||0)})});
 const L=Object.entries(agg).map(([p,a])=>({p,a,t:a.reduce((x,y)=>x+y,0)})).filter(x=>x.t>0).sort((x,y)=>y.t-x.t),T=FM.map((_,i)=>L.reduce((s,x)=>s+x.a[i],0)),TT=T.reduce((a,b)=>a+b,0),cols=FM.map((_,i)=>i).filter(i=>T[i]>0),mx=L.length?L[0].t:1,cm=cols.map(i=>Math.max(...L.map(x=>x.a[i]))||1);
 $('pv-head').innerHTML='<tr><th>#</th><th>Tỉnh</th>'+cols.map(i=>`<th style="--hc:${FC[FM[i]]}"><span class="dt" style="background:${FC[FM[i]]}"></span><span class="ln">${FL[FM[i]]}</span><span class="sn">${FS[FM[i]]}</span></th>`).join('')+'<th>Tổng</th><th>Tỷ trọng</th></tr>';
 const med=['🥇','🥈','🥉'],show=L;
 $('pv-body').innerHTML=show.map((x,k)=>`<tr><td class="pv-r">${med[k]||k+1}</td><td class="pv-n"><span class="ln">${esc(PVN[x.p]||x.p)}</span><span class="sn">${esc(x.p)}</span><small>${esc(x.p)}</small></td>`+cols.map((i,ci)=>{const v=x.a[i];if(!v)return '<td class="z">0</td>';const rgb=HX(FC[FM[i]]),al=(0.04+Math.sqrt(v/cm[ci])*0.26).toFixed(3);return `<td style="background:rgba(${rgb},${al})!important">${nf(v)}</td>`}).join('')+`<td>${nf(x.t)}</td><td class="pv-s">${pct(x.t,TT)}<span class="bar2" style="width:${Math.max(3,x.t/mx*80)}px"></span></td></tr>`).join('');
 $('pv-foot').innerHTML=`<tr class="tot"><td></td><td><span class="ln">Tổng ${L.length} tỉnh</span><span class="sn">Tổng</span></td>${cols.map(i=>`<td>${nf(T[i])}</td>`).join('')}<td>${nf(TT)}</td><td>100%</td></tr>`;pvFit();
 const t3=L.slice(0,3).reduce((s,x)=>s+x.t,0),top=L[0];
 $('pv-ins').innerHTML=top?`<span>Dẫn đầu: <b>${esc(PVN[top.p]||top.p)}</b> (${nf(top.t)} gói · ${pct(top.t,TT)})</span><span>Top 3 tỉnh chiếm <b>${pct(t3,TT)}</b></span><span>SDE10 chiếm <b>${pct(T[0],TT)}</b> sản lượng</span>${T[7]?`<span>Gói miễn phí: <b>${nf(T[7])}</b></span>`:''}`:''}

let selM=null;
function renderTop(){const Mx=REV.M;if(!Mx||Mx.length<3)return;const h=Mx[0],cols=h.map((x,i)=>({i,m:(String(x).match(/(\d{2}\/\d{4})/)||[])[1],lk:/lũy/i.test(x)})).filter(c=>c.m||c.lk);
 const sel=$('rv-msel');if(!cols.some(c=>String(c.i)===selM)){const last=cols.filter(c=>c.m).pop();selM=String(last.i)}
 sel.innerHTML=cols.slice().reverse().map(c=>`<option value="${c.i}"${String(c.i)===selM?' selected':''}>${c.lk?'Lũy kế':'Tháng '+c.m}</option>`).join('');
 const c=cols.find(c=>String(c.i)===selM),rows=Mx.slice(1).filter(r=>!/^tổng$/i.test(r[0])),tot=rows.reduce((a,r)=>a+(+r[c.i]||0),0);
 const top=rows.slice().sort((a,b)=>b[c.i]-a[c.i]).slice(0,10),lab=c.lk?'lũy kế':'tháng '+c.m;
 $('rv-tt').innerHTML='<span>Top 10 tỉnh theo sản lượng<span class="hm"> · '+lab+'</span></span>';
 draw('rv-t',{type:'bar',data:{labels:top.map(r=>r[0]),datasets:[{label:'Sản lượng',data:top.map(r=>r[c.i]),backgroundColor:'#ec4899',borderRadius:5,maxBarThickness:22}]},
  options:{responsive:true,maintainAspectRatio:false,animation:{duration:500},indexAxis:'y',plugins:{legend:{display:false},tooltip:tt(x=>' '+nf(x.raw)+' gói · '+(tot?(x.raw/tot*100).toFixed(1).replace('.',','):0)+'% tổng cả nước')},
   scales:{x:{beginAtZero:true,grid:{color:'#f1f5f9'},ticks:{color:'#94a3b8',font:{size:11},callback:v=>nf(v)}},y:{grid:{display:false},ticks:{color:'#475569',font:{size:11}}}}}})}
$('rv-msel').onchange=e=>{selM=e.target.value;renderTop()};
let selP='lk';
function renderTopDT(){const base={responsive:true,maintainAspectRatio:false,animation:{duration:500}},ax={y:{beginAtZero:true,grid:{color:'#f1f5f9'},ticks:{color:'#94a3b8',font:{size:11}}}};
 const PP=REV.PP,D=REV.D;let months=[];
 if(PP&&PP.length>1){months=[...new Set(PP.slice(1).map(r=>String(r[1])))].filter(m=>/^\d{2}\/\d{4}$/.test(m)).sort((a,b)=>a.slice(3)+a.slice(0,2)<b.slice(3)+b.slice(0,2)?-1:1)}
 if(selP!=='lk'&&!months.includes(selP))selP='lk';
 $('rv-psel').innerHTML=['lk'].concat(months.slice().reverse()).map(m=>`<option value="${m}"${m===selP?' selected':''}>${m==='lk'?'Lũy kế':'Tháng '+m}</option>`).join('');
 let rows;
 if(selP==='lk'){rows=REV.P.slice(1).filter(r=>!/^tổng$/i.test(r[0])).map(r=>({p:r[0],v:+r[3]||0,sl:+r[1]||0}))}
 else{const dh=D[0],si=dh.indexOf('SL '+selP),di=dh.findIndex(x=>String(x).startsWith('DT gói cước '+selP)),price={};
  D.slice(1).forEach(r=>{if(!r[0]||/^tổng$/i.test(r[0]))return;const sl=+r[si]||0;price[String(r[0]).trim()]=sl?(+r[di]||0)/sl:0});
  const ph=PP[0],agg={};PP.slice(1).filter(r=>String(r[1])===selP).forEach(r=>{const a=agg[r[0]]=agg[r[0]]||{v:0,sl:0};ph.forEach((h,j)=>{if(j<2||/^tổng$/i.test(h))return;const q=+r[j]||0;a.v+=q*(price[String(h).trim()]||0);a.sl+=q})});
  rows=Object.keys(agg).map(p=>({p,v:agg[p].v,sl:agg[p].sl}))}
 const P=rows.sort((a,b)=>b.v-a.v).slice(0,10);
 $('rv-pt').textContent='Top 10 tỉnh theo doanh thu gói cước '+(selP==='lk'?'lũy kế':'tháng '+selP)+' (triệu đồng)';
 const mil=v=>selP==='lk'?Math.round(v/1e6):Math.round(v/1e5)/10;
 draw('rv-p',{type:'bar',data:{labels:P.map(r=>r.p),datasets:[{label:'DT gói cước',data:P.map(r=>mil(r.v)),backgroundColor:'#14b8a6',borderRadius:5,maxBarThickness:22}]},
  options:{...base,indexAxis:'y',plugins:{legend:{display:false},tooltip:tt(c=>' '+String(c.raw).replace('.',',')+' triệu · '+nf(P[c.dataIndex].sl)+' gói')},scales:{x:{...ax.y,ticks:{...ax.y.ticks,callback:v=>nf(v)}},y:{grid:{display:false},ticks:{color:'#475569',font:{size:11}}}}}})}
$('rv-psel').onchange=e=>{selP=e.target.value;renderTopDT()};

const SHEET_BASE='https://docs.google.com/spreadsheets/d/1k5snpTpM2oBhgFpBUCNR3eMuyyVfNMxFkv6vLf7oSn8/gviz/tq?tqx=out:csv&sheet=';
const num=x=>{const v=parseInt(String(x==null?'':x).replace(/[^\d-]/g,''),10);return isNaN(v)?0:v};
async function fetchTab(name,numFrom){const r=await fetch(SHEET_BASE+encodeURIComponent(name)+'&t='+Date.now(),{cache:'no-store'});if(!r.ok)throw new Error('rev');
 const rows=csvParse(await r.text()).filter(x=>(x[0]||'').trim());if(rows.length<2)throw new Error('rev');
 return rows.map((x,i)=>i===0?x.map(c=>c.trim()):x.map((c,j)=>j<numFrom?c.trim():num(c)))}
// Số liệu ngày dự phòng (dùng cho Báo cáo SL-DT ngày khi report chưa có ngày đó): SL theo sheet, DT gói cước = SL × giá niêm yết
const DX_URL='https://docs.google.com/spreadsheets/d/19jOuOyNTawFQDJ_CrorS4KOHPSqJDI69_UTLeEP6mkI/gviz/tq?tqx=out:csv&headers=0&gid=1473787936';
const DX_COLS=[['VCLOUD_SDEFENDER_SCA11',11000],['VCLOUD_SDEFENDER_SDR28',28000],['SDE10',10000],['MI_SDE35',35000],['MI_SCAM99',99000],['MI_SCAM99_6M',594000],['MI_SCAM99_12M',1188000],['MI_SDE125',125000],['MI_SDE125_6M',750000],['MI_SDE125_12M',1500000]];
const TB_URL='https://docs.google.com/spreadsheets/d/19jOuOyNTawFQDJ_CrorS4KOHPSqJDI69_UTLeEP6mkI/gviz/tq?tqx=out:csv&headers=0&gid=777000001&range=A54:M143';
async function fetchTB(){const r=await fetch(TB_URL+'&t='+Date.now(),{cache:'no-store'});if(!r.ok)throw new Error('tb');const out=[];
 csvParse(await r.text()).forEach(x=>{const m=String(x[0]||'').trim();if(!/^\d{2}\/\d{4}$/.test(m))return;const raw=[3,4,5,6,7,9,10,11,12].map(i=>String(x[i]==null?'':x[i]).trim());if(raw.every(v=>v===''))return;out.push([m,String(x[1]||'').trim(),String(x[2]||'').trim(),...raw.map(num)])});if(!out.length)throw new Error('tb');return out}
async function fetchDX(){const r=await fetch(DX_URL+'&t='+Date.now(),{cache:'no-store'});if(!r.ok)throw new Error('dx');const out=[];
 csvParse(await r.text()).forEach(x=>{const d=String(x[0]||'').trim();if(!/^\d{2}\/\d{2}\/\d{4}$/.test(d))return;DX_COLS.forEach(([c,p],i)=>{const q=num(x[1+2*i]);if(q)out.push([d,c,q,q*p])})});return out}
async function chkRev(){try{const[T,P,G,M,D,K,C,PK2,WK,PP,DY]=await Promise.all([fetchTab('DT theo tháng',1),fetchTab('DT theo tỉnh',1),fetchTab('DT theo gói',1),fetchTab('SL tỉnh theo tháng',1),fetchTab('DT theo dịch vụ',1),fetchTab('SL theo nhóm kênh',1).catch(()=>REV.K),fetchTab('SL theo kênh bán',2).catch(()=>REV.C),fetchTab('Kênh theo gói',4).catch(()=>REV.P),fetchTab('Kênh theo tuần',7).catch(()=>REV.W),fetchTab('SL gói theo tỉnh',2).catch(()=>REV.PP),fetchTab('DT theo ngày',2).catch(()=>REV.DY)]);
 const DX=await fetchDX().catch(()=>REV.DX||[]);const TB=await fetchTB().catch(()=>REV.TB||[]);const nr={T,P,G,M,D,K,C,P2:PK2,W:WK,PP,DY,DX,TB};if(JSON.stringify(nr)!==JSON.stringify(REV)){REV=nr;renderRev();saveCache()}}catch(e){}}

const CKEY='sd_collapsed_v1';let CS={};try{CS=JSON.parse(localStorage.getItem(CKEY))||{}}catch(e){}
const CHEV='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>';
function cardKey(c){const t=c.querySelector('.card-title');return t?t.id||t.textContent.trim().slice(0,28):''}
function saveCS(){try{localStorage.setItem(CKEY,JSON.stringify(CS))}catch(e){}}
function resizeCharts(){Object.values(CH).forEach(c=>{try{c.resize()}catch(e){}})}
function setCard(c,collapsed,save){c.classList.toggle('collapsed',collapsed);const b=c.querySelector(':scope>.card-head .cbtn');if(b)b.setAttribute('aria-expanded',String(!collapsed));if(save){CS[cardKey(c)]=collapsed?1:0;saveCS()}}
function initCollapse(){document.querySelectorAll('.card').forEach(c=>{const h=c.querySelector(':scope>.card-head');if(!h||!c.querySelector(':scope>.card-body')||h.querySelector('.cbtn'))return;
 const b=document.createElement('button');b.type='button';b.className='cbtn';b.title='Ẩn / hiện mục này';b.innerHTML=CHEV;b.setAttribute('aria-label','Ẩn hoặc hiện mục');
 b.onclick=()=>{setCard(c,!c.classList.contains('collapsed'),true);if(!c.classList.contains('collapsed'))setTimeout(resizeCharts,30)};
 const sel=h.querySelector('.msel');if(sel)h.insertBefore(b,null);else h.appendChild(b);
 if(CS[cardKey(c)])setCard(c,true,false)})}
$('pk-m').querySelectorAll('button').forEach(b=>b.onclick=()=>{pkMet=b.dataset.v;$('pk-m').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));renderPK()});$('pk-p').onchange=e=>{pkSel=e.target.value;pkWk='all';renderPK()};$('pk-wk').onchange=e=>{pkWk=e.target.value;renderPK()};
$('kn-m').querySelectorAll('button').forEach(b=>b.onclick=()=>{knMet=b.dataset.v;$('kn-m').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));renderKN()});
let drDay='';
function tbPkg(day){const T=REV&&REV.TB;if(!T||!T.length)return null;const ms=[...new Set(T.map(x=>x[0]))].sort((a,b)=>a.slice(3)+a.slice(0,2)<b.slice(3)+b.slice(0,2)?-1:1),want=day?day.slice(3):'',m=ms.includes(want)?want:ms[ms.length-1];
 const nm=p=>p.replace(/\s*\(0?1 tháng\)/,'').replace(/\s*\(6 tháng\)/,' 6M').replace(/\s*\(12 tháng\)/,' 12M').trim(),o={};T.filter(x=>x[0]===m).forEach(x=>{o[nm(x[1])]=tbAgg([x])});o._t=tbAgg(T.filter(x=>x[0]===m));o._m=m;return o}
const tbCells=a=>a?[nf(a.cuoi),tbP(a.rgh),tbP(a.roi),tbP(a.r7),nf(a.mau)]:['–','–','–','–','–'];
function drData(mode){const D2=REV.D;if(!D2||D2.length<3)return null;const rows=D2.slice(1).filter(r=>r[0]&&!/^tổng$/i.test(r[0]));
 const DY0=(REV.DY||[]).slice(1).filter(r=>r[0]&&/^\d{2}\/\d{2}\/\d{4}$/.test(String(r[0])));const has=new Set(DY0.map(r=>String(r[0])));
 const DXa=(REV.DX||[]),DY=mode==='rp'?DY0:mode==='it'?DXa:window.DR_NODX?DY0:DY0.concat(DXa.filter(r=>!has.has(String(r[0]))));const DD=mode?DY0.concat(DXa):DY;if(!DD.length)return null;
 const key=d=>d.slice(6)+d.slice(3,5)+d.slice(0,2),days=[...new Set(DD.map(r=>String(r[0])))].sort((a,b)=>key(a)<key(b)?1:-1);
 if(!days.includes(drDay))drDay=days[0];const o={};DY.forEach(r=>{if(String(r[0])!==drDay)return;const k=String(r[1]).trim(),a=o[k]||(o[k]={sl:0,dt:0});a.sl+=+r[2]||0;a.dt+=+r[3]||0});
 const ORD=['SDE10','SDE125','SCAM99','SDE35','SCA11','SDR28'],grp=r=>!(+r[1])?2:/_(6M|12M)$/i.test(r[0])?1:0,ix=r=>{const i=ORD.indexOf(SNM(r[0]));return i<0?99:i};
 const list=rows.slice().sort((a,b)=>grp(a)-grp(b)||ix(a)-ix(b)).map(r=>{const v=o[String(r[0]).trim()]||{sl:0,dt:0};return{name:SNM(r[0]),free:!(+r[1]),sl:v.sl,dt:v.dt,dv:Math.round(v.sl*(+r[1]||0))}});
 const pr={};rows.forEach(r=>pr[String(r[0]).trim()]=+r[1]||0);const kd=key(drDay);
 const cum=f=>{const a={sl:0,dt:0,dv:0};DY.forEach(r=>{const d=String(r[0]),k=key(d);if(k>kd||!f(d))return;const q=+r[2]||0;a.sl+=q;a.dt+=+r[3]||0;a.dv+=q*(pr[String(r[1]).trim()]||0)});a.dv=Math.round(a.dv);return a};
 const mtd=cum(d=>d.slice(3)===drDay.slice(3)),ytd=cum(d=>d.slice(6)===drDay.slice(6));
 const lm='Doanh thu tháng '+parseInt(drDay.slice(3,5))+' (đến '+drDay.slice(0,5)+')',ly='Doanh thu lũy kế năm '+drDay.slice(6)+' (đến '+drDay.slice(0,5)+')';
 const up=' (đến '+drDay.slice(0,5)+')';return{days,has:DY.some(r=>String(r[0])===drDay),list,cums:[{lb:lm,ls:'DT tháng '+parseInt(drDay.slice(3,5)),up,...mtd},{lb:ly,ls:'DT lũy kế năm '+drDay.slice(6),up,...ytd}],tot:{sl:list.reduce((a,x)=>a+x.sl,0),dt:list.reduce((a,x)=>a+x.dt,0),dv:list.reduce((a,x)=>a+x.dv,0)}}}
function renderDR(){const d=drData('rp'),c=$('dr-card');if(!c)return;if(!d){c.style.display='none';return}c.style.display='';
 const s=$('dr-day');s.innerHTML=d.days.map(x=>`<option value="${x}">${x}</option>`).join('');s.value=drDay;
 const it=(()=>{try{return drData('it')}catch(e){return null}})(),V=window.DRV||'rp',lp=x=>`<td class="${x>0?'up':x<0?'dn':''}">${x>0?'+'+nf(x):x<0?'−'+nf(-x):'0'}</td>`,nm=x=>`${esc(x.name)}${x.free?' <span class="free">Miễn phí</span>':''}`;
 document.querySelectorAll('#dr-src button').forEach(b=>{b.classList.toggle('on',b.dataset.v===V);b.disabled=b.dataset.v!=='rp'&&!it});
 const tb=$('dr-tbl');tb.classList.toggle('drt-it',V==='it');tb.classList.toggle('drt-cmp',V==='cmp');
 const H2='<tr><th rowspan="2">STT</th><th rowspan="2">Gói cước</th><th rowspan="2">Sản lượng</th><th colspan="2" class="grp">Doanh thu (đ)</th></tr><tr><th>Gói cước</th><th>Dịch vụ</th></tr>';
 const one=(D,note)=>{$('dr-head').innerHTML=H2;$('dr-rph').textContent=note;$('dr-body').innerHTML=D.list.map((x,i)=>`<tr><td>${i+1}</td><td>${nm(x)}</td><td>${nf(x.sl)}</td><td>${nf(x.dt)}</td><td>${nf(x.dv)}</td></tr>`).join('')+`<tr class="tot"><td colspan="2">Tổng</td><td>${nf(D.tot.sl)}</td><td>${nf(D.tot.dt)}</td><td>${nf(D.tot.dv)}</td></tr>`+D.cums.slice(0,V==='it'?1:2).map(c=>`<tr class="cum"><td colspan="2"><span class="lf">${c.lb}</span><span class="ls">${c.ls}<small>${c.up}</small></span></td><td>${nf(c.sl)}</td><td>${nf(c.dt)}</td><td>${nf(c.dv)}</td></tr>`).join('')};
 if(V==='it'&&it){one(it,'Sheet sản lượng ngày IT gửi · '+drDay+(it.has?'':' · chưa có số ngày này')+' · DT tính theo giá gói');return}
 if(V==='cmp'&&it){$('dr-rph').textContent='Report so với IT gửi · '+drDay+(d.has&&it.has?'':' · '+(d.has?'IT':'report')+' chưa có số ngày này')+' · lệch = IT − report';
  $('dr-head').innerHTML='<tr><th rowspan="2">STT</th><th rowspan="2">Gói cước</th><th colspan="3" class="grp">Sản lượng</th><th colspan="3" class="grp">DT gói cước (đ)</th></tr><tr><th>Report</th><th>IT gửi</th><th>Lệch</th><th>Report</th><th>IT gửi</th><th>Lệch</th></tr>';
  const ok=d.has&&it.has,L=(a,b)=>ok?lp(a-b):'<td>–</td>',row=(lb,a,b,cls)=>`<tr class="${cls}"><td ${cls?'colspan="2"':''}>${lb}</td><td>${nf(a.sl)}</td><td>${nf(b.sl)}</td>${L(b.sl,a.sl)}<td>${nf(a.dt)}</td><td>${nf(b.dt)}</td>${L(b.dt,a.dt)}</tr>`;
  $('dr-body').innerHTML=d.list.map((x,i)=>`<tr><td>${i+1}</td><td>${nm(x)}</td><td>${nf(x.sl)}</td><td>${nf(it.list[i].sl)}</td>${L(it.list[i].sl,x.sl)}<td>${nf(x.dt)}</td><td>${nf(it.list[i].dt)}</td>${L(it.list[i].dt,x.dt)}</tr>`).join('')
   +row('Tổng',d.tot,it.tot,'tot')+`<tr class="cum"><td colspan="2">${esc(d.cums[0].lb)}</td><td>${nf(d.cums[0].sl)}</td><td>${nf(it.cums[0].sl)}</td>${lp(it.cums[0].sl-d.cums[0].sl)}<td>${nf(d.cums[0].dt)}</td><td>${nf(it.cums[0].dt)}</td>${lp(it.cums[0].dt-d.cums[0].dt)}</tr>`;return}
 one(d,'Report · sản lượng, doanh thu ngày '+drDay+(d.has?'':' · report chưa có số ngày này'))}
$('dr-src').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;e.stopPropagation();window.DRV=b.dataset.v;renderDR()});
async function rpJpg(m){const b=$(m.btn),lb=b.querySelector('span'),o0=lb.textContent;b.disabled=true;lb.textContent='…';
 try{if(document.fonts&&document.fonts.ready)await document.fonts.ready;
 const F='"Be Vietnam Pro","Segoe UI",system-ui,-apple-system,sans-serif',S=2,P=36,RH=42,H1=40,H2=38,HH=H1+H2,cv=document.createElement('canvas'),x=cv.getContext('2d');
 const rows=m.list.map((r,i)=>({c:[String(i+1),r.name,nf(r.sl),nf(r.dt),nf(r.dv)].concat(r.ext||[]),free:r.free})).concat(m.tail);
 const hd=['STT','Gói cước','Sản lượng','Gói cước','Dịch vụ'].concat(m.tbh||[]),NC=hd.length,fH='700 14px '+F,fR='500 15px '+F,fB='800 15px '+F,FB=86;
 const fL='700 15px '+F,W=hd.map((h,i)=>{x.font=fH;let w=x.measureText(h).width;rows.forEach(r=>{if(i===1&&(r.tot||r.cum))return;x.font=r.tot?fB:r.cum?fL:i===1?'600 15px '+F:fR;let m=x.measureText(r.c[i]).width;if(i===1&&r.free)m+=FB;w=Math.max(w,m)});return Math.ceil(w)+(i===0?28:40)});
 W[0]=Math.max(W[0],56);W[3]=W[4]=Math.max(W[3],W[4]);if(NC>5){const mw=Math.max(...W.slice(5));for(let i=5;i<NC;i++)W[i]=mw}
 {let need=0;rows.forEach(r=>{if(r.tot||r.cum){x.font=r.tot?fB:fL;need=Math.max(need,Math.ceil(x.measureText(r.c[1]).width)+36)}});if(W[0]+W[1]<need)W[1]=need-W[0]}
 let TW=W.reduce((a,b)=>a+b,0);const MIN=700;if(TW<MIN){const ex=MIN-TW,e=Math.floor(ex/3);W[2]+=e;W[3]+=e;W[4]+=ex-2*e;TW=MIN}
 const CW=TW+P*2,top=P+100+(m.l1?14:0),BH=HH+RH*rows.length,NB=m.note?96:0,T2=m.t2,T2H=T2?56+40+RH*(T2.rows.length+1):0,CH=top+BH+60+NB+T2H;cv.width=CW*S;cv.height=CH*S;x.scale(S,S);
 x.fillStyle='#fff';x.fillRect(0,0,CW,CH);const g=x.createLinearGradient(0,0,CW,0);g.addColorStop(0,'#6366f1');g.addColorStop(1,'#a78bfa');x.fillStyle=g;x.fillRect(0,0,CW,6);
 x.textBaseline='middle';x.textAlign='center';x.fillStyle='#1e1b4b';x.font='800 23px '+F;x.fillText(m.title,CW/2,P+22);
 x.fillStyle='#475569';x.font='600 14.5px '+F;x.fillText(m.sub||'Dịch vụ VNPT S-Defender',CW/2,P+56);
 const rr=(X,Y,w,h,r)=>{x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()};
 if(m.l1){x.textAlign='left';x.fillStyle='#3730a3';x.font='800 14px '+F;x.fillText(m.l1,P+2,top-14)}
 x.save();rr(P,top,TW,BH,10);x.clip();x.fillStyle='#eef2ff';x.fillRect(P,top,TW,HH);
 const cx=i=>P+W.slice(0,i).reduce((a,b)=>a+b,0);
 const gw=i=>W.slice(i,NC).reduce((a,b)=>a+b,0);if(NC>5){x.fillStyle='#e3f8ee';x.fillRect(cx(5),top,gw(5),HH)}x.fillStyle='#c7d2fe';x.fillRect(cx(3)+8,top+H1,W[3]+W[4]-16,1);if(NC>5){x.fillStyle='#a7f3d0';x.fillRect(cx(5)+8,top+H1,gw(5)-16,1)}
 x.font=fH;x.fillStyle='#4338ca';
 [0,1,2].forEach(i=>{x.textAlign=i===1?'left':i===0?'center':'right';x.fillText(hd[i].toUpperCase(),i===1?cx(i)+16:i===0?cx(i)+W[i]/2:cx(i)+W[i]-16,top+HH/2)});
 x.textAlign='center';x.fillText('DOANH THU (Đ)',cx(3)+(W[3]+W[4])/2,top+H1/2);x.textAlign='right';x.fillText('GÓI CƯỚC',cx(3)+W[3]-16,top+H1+H2/2);x.fillText('DỊCH VỤ',cx(4)+W[4]-16,top+H1+H2/2);if(NC>5){x.fillStyle='#047857';x.textAlign='center';x.fillText(m.tbg||'THUÊ BAO',cx(5)+gw(5)/2,top+H1/2);x.textAlign='right';for(let i=5;i<NC;i++)x.fillText(hd[i].toUpperCase(),cx(i)+W[i]-16,top+H1+H2/2)}
 rows.forEach((r,j)=>{const Y=top+HH+RH*j;x.fillStyle=r.tot?'#eef2ff':r.cmp?'#fff7ed':r.cum?'#f5f3ff':(j%2?'#f8fafc':'#fff');x.fillRect(P,Y,TW,RH);x.fillStyle=r.tot?'#818cf8':r.cum?'#ddd6fe':'#e2e8f0';x.fillRect(P,Y,TW,r.tot?2:1);
  r.c.forEach((t,i)=>{x.font=r.tot?fB:r.cum?'700 15px '+F:i===1?'600 15px '+F:fR;x.fillStyle=(i>=5&&!r.cum)?(r.tot?'#065f46':'#047857'):r.tot?'#1e1b4b':r.cmp?(i>1&&/^\+/.test(t)?'#15803d':i>1&&/^[-−]/.test(t)?'#b91c1c':'#9a3412'):r.cum?'#5b21b6':i===0?'#64748b':i===1?'#0f172a':'#334155';x.textAlign=i===0?'center':i===1?'left':'right';
   const span=i===1&&(r.tot||r.cum),tx=span?cx(0)+16:i===0?cx(i)+W[i]/2:i===1?cx(i)+16:cx(i)+W[i]-16;if(span)x.textAlign='left';x.fillText(t,tx,Y+RH/2+1);
   if(i===1&&r.free){const bx=tx+x.measureText(t).width+8;x.font='700 11.5px '+F;const bw=x.measureText('Miễn phí').width+14;x.fillStyle='#dcfce7';rr(bx,Y+RH/2-10,bw,20,10);x.fill();x.fillStyle='#166534';x.textAlign='left';x.fillText('Miễn phí',bx+7,Y+RH/2+1)}})});
 x.fillStyle='#e0e7ff';for(let i=1;i<NC;i++){const X=cx(i);if(i===4||i>5)x.fillRect(X,top+H1+8,1,H2-16);else x.fillRect(X,top+8,1,HH-16)}
 for(let i=1;i<NC;i++){x.fillStyle='#eef2f7';x.fillRect(cx(i),top+HH,1,RH*(i===1?m.list.length:rows.length))}
 x.restore();x.strokeStyle='#c7d2fe';x.lineWidth=1;rr(P+.5,top+.5,TW-1,BH-1,10);x.stroke();
 if(m.note){const Y=top+BH+18;x.fillStyle='#ecfdf5';rr(P,Y,TW,78,10);x.fill();x.strokeStyle='#a7f3d0';x.lineWidth=1;rr(P+.5,Y+.5,TW-1,77,10);x.stroke();x.fillStyle='#10b981';x.fillRect(P,Y+10,4,58);
  x.textAlign='left';x.fillStyle='#065f46';x.font='800 14px '+F;x.fillText(m.note.t,P+18,Y+22);const cw=(TW-36)/m.note.c.length;
  m.note.c.forEach((c,i)=>{const X=P+18+cw*i;x.fillStyle='#047857';x.font='800 17px '+F;x.fillText(c[1],X,Y+48);x.fillStyle='#64748b';x.font='600 11.5px '+F;x.fillText(c[0],X,Y+66)})}
 if(T2){const Y0=top+BH+NB+44,th=40,nr=T2.rows.length+1,H2b=th+RH*nr;x.textAlign='left';x.fillStyle='#047857';x.font='800 14px '+F;x.fillText(T2.title,P+2,Y0-14);
  x.font=fR;const w2=T2.hd.map((h,i)=>{x.font=fH;let w=x.measureText(h).width;T2.rows.concat([T2.tot]).forEach(r=>{x.font=i===1?'600 15px '+F:fR;w=Math.max(w,x.measureText(r[i]).width)});return Math.ceil(w)+(i===0?28:40)});
  w2[0]=Math.max(w2[0],W[0]);w2[1]=Math.max(w2[1],150);{const cw=(TW-w2[0]-w2[1])/(w2.length-2);for(let i=2;i<w2.length;i++)w2[i]=cw}
  const c2=i=>P+w2.slice(0,i).reduce((a,b)=>a+b,0);x.save();rr(P,Y0,TW,H2b,10);x.clip();x.fillStyle='#e3f8ee';x.fillRect(P,Y0,TW,th);x.font='700 12.5px '+F;x.fillStyle='#047857';
  T2.hd.forEach((h,i)=>{x.textAlign=i===0?'center':i===1?'left':'right';x.fillText(h.toUpperCase(),i===0?c2(i)+w2[i]/2:i===1?c2(i)+16:c2(i)+w2[i]-12,Y0+th/2)});
  T2.rows.concat([T2.tot]).forEach((r,j)=>{const Y=Y0+th+RH*j,tot=j===nr-1;x.fillStyle=tot?'#e7f8ef':(j%2?'#f8fafc':'#fff');x.fillRect(P,Y,TW,RH);x.fillStyle=tot?'#34d399':'#e2e8f0';x.fillRect(P,Y,TW,tot?2:1);
   r.forEach((t,i)=>{x.font=tot?fB:i===1?'600 15px '+F:fR;x.fillStyle=tot?'#065f46':i===0?'#64748b':i===1?'#0f172a':'#047857';x.textAlign=i===0?'center':i===1?'left':'right';x.fillText(t,i===0?c2(i)+w2[i]/2:i===1?c2(i)+16:c2(i)+w2[i]-16,Y+RH/2+1)})});
  for(let i=1;i<w2.length;i++){x.fillStyle='#d1fae5';x.fillRect(c2(i),Y0+8,1,H2b-16)}
  x.restore();x.strokeStyle='#a7f3d0';x.lineWidth=1;rr(P+.5,Y0+.5,TW-1,H2b-1,10);x.stroke()}
 const n=new Date();x.font='500 12px '+F;x.fillStyle='#94a3b8';x.textAlign='right';x.fillText('S-Defender · xuất lúc '+pad(n.getHours())+':'+pad(n.getMinutes())+' '+pad(n.getDate())+'/'+pad(n.getMonth()+1)+'/'+n.getFullYear(),CW-P,CH-26);
 const a=document.createElement('a');a.download=m.file;a.href=cv.toDataURL('image/jpeg',.95);document.body.appendChild(a);a.click();a.remove()
 }catch(e){alert('Không tạo được ảnh, vui lòng thử lại.')}b.disabled=false;lb.textContent=o0}

function drModel(){const d=drData();if(!d)return null;const tp=(()=>{try{return tbPkg(drDay)}catch(e){return null}})();d.list=d.list.map(r=>Object.assign({},r,tp?{ext:tbCells(tp[r.name])}:{}));return{btn:'dr-jpg',title:'BÁO CÁO SL-DT NGÀY '+drDay,list:d.list,file:'SDF-bao-cao-SL-DT-ngay-'+drDay.split('/').reverse().join('-')+'.jpg',
 tail:[{c:['','Tổng',nf(d.tot.sl),nf(d.tot.dt),nf(d.tot.dv)].concat(tp?tbCells(tp._t):[]),tot:1}].concat(d.cums.map(c=>({c:['',c.ls+c.up,nf(c.sl),nf(c.dt),nf(c.dv)].concat(tp?['','','','','']:[]),cum:1}))),
 tbh:tp?['TB active','Gia hạn','Rời gói','Hủy PTM 7N','MAU']:null,tbg:tp?'THUÊ BAO T'+parseInt(tp._m)+(tp._m===drDay.slice(3)?' (ĐẾN NAY)':''):''}}
function drJpg(){const m=drModel();if(m)return rpJpg(m)}

$('dr-jpg').onclick=e=>{e.stopPropagation();drJpg()};$('dr-day').onchange=e=>{drDay=e.target.value;renderDR()};
async function dvJpg(){const b=$('dv-jpg'),lb=b.querySelector('span'),o=lb.textContent;b.disabled=true;lb.textContent='…';
 try{if(document.fonts&&document.fonts.ready)await document.fonts.ready;
 const F='"Be Vietnam Pro","Segoe UI",system-ui,-apple-system,sans-serif';
 const th=[...document.querySelectorAll('#dv-head th')].map(e=>e.textContent.trim());
 const rs=[...document.querySelectorAll('#dv-body tr')].map(tr=>{const td=[...tr.children];return{tot:tr.classList.contains('tot'),free:!!tr.querySelector('.free'),c:td.map((x,i)=>i===0?(x.childNodes[0]?x.childNodes[0].textContent:'').trim():x.textContent.trim()),k:td.map(x=>{const q=x.querySelector('.up,.dn');return q?q.className:''})}});
 const ot=id=>{const e=$(id);return e&&e.selectedIndex>=0?e.options[e.selectedIndex].text:''};
 const sub=['Kỳ: '+ot('dv-per')];if(dvSel!=='all'&&dvWk!=='all')sub.push(ot('dv-wk'));if(dvSel!=='all'&&dvDay!=='all')sub.push('Ngày '+ot('dv-dy'));
 const S=2,P=32,RH=40,HH=52,cv=document.createElement('canvas'),x=cv.getContext('2d');
 const fH='700 13px '+F,fR='500 14px '+F,fB='800 14px '+F,FB=82;
 x.font=fH;const W=th.map((h,i)=>{x.font=fH;let w=x.measureText(h).width;rs.forEach(r=>{x.font=r.tot?fB:fR;let m=x.measureText(r.c[i]||'').width;if(i===0&&r.free)m+=FB;w=Math.max(w,m)});return Math.ceil(w)+(i===0?36:30)});
 let TW=W.reduce((a,b)=>a+b,0);if(TW<860){W[0]+=860-TW;TW=860}
 const CW=TW+P*2,top=P+92,CH=top+HH+RH*rs.length+58;cv.width=CW*S;cv.height=CH*S;x.scale(S,S);
 x.fillStyle='#ffffff';x.fillRect(0,0,CW,CH);const g=x.createLinearGradient(0,0,CW,0);g.addColorStop(0,'#6366f1');g.addColorStop(1,'#a78bfa');x.fillStyle=g;x.fillRect(0,0,CW,6);
 x.textBaseline='middle';x.textAlign='left';x.fillStyle='#1e1b4b';x.font='800 21px '+F;x.fillText('Doanh thu theo từng dịch vụ (gói cước)',P,P+18);
 x.fillStyle='#475569';x.font='600 14.5px '+F;x.fillText(sub.join('  ·  '),P,P+52);
 const rr=(X,Y,w,h,r)=>{x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()};
 x.save();rr(P,top,TW,HH+RH*rs.length,10);x.clip();
 x.fillStyle='#eef2ff';x.fillRect(P,top,TW,HH);
 let X=P;th.forEach((h,i)=>{x.font=fH;x.fillStyle='#4338ca';x.textAlign=i===0?'left':'right';x.fillText(h,i===0?X+16:X+W[i]-14,top+HH/2);X+=W[i]});
 rs.forEach((r,j)=>{const Y=top+HH+RH*j;x.fillStyle=r.tot?'#eef2ff':(j%2?'#f8fafc':'#ffffff');x.fillRect(P,Y,TW,RH);
  if(r.tot){x.fillStyle='#818cf8';x.fillRect(P,Y,TW,2)}else{x.fillStyle='#e2e8f0';x.fillRect(P,Y,TW,1)}
  let X=P;r.c.forEach((t,i)=>{x.font=r.tot?fB:fR;x.textAlign=i===0?'left':'right';const k=r.k[i];x.fillStyle=r.tot&&!k?'#1e1b4b':k.includes('up')?'#15803d':k.includes('dn')?'#b91c1c':i===0?'#0f172a':'#334155';
   if(k||r.tot&&i>0)x.font=(r.tot?'800 ':'700 ')+'14px '+F;
   x.fillText(t,i===0?X+16:X+W[i]-14,Y+RH/2+1);
   if(i===0&&r.free){const tw=x.measureText(t).width,bx=X+16+tw+8;x.font='700 11px '+F;const bw=x.measureText('Miễn phí').width+14;x.fillStyle='#dcfce7';rr(bx,Y+RH/2-10,bw,20,10);x.fill();x.fillStyle='#166534';x.textAlign='left';x.fillText('Miễn phí',bx+7,Y+RH/2+1)}
   X+=W[i]})});
 x.restore();x.strokeStyle='#c7d2fe';x.lineWidth=1;rr(P+.5,top+.5,TW-1,HH+RH*rs.length-1,10);x.stroke();
 X=P;x.fillStyle='#e0e7ff';for(let i=0;i<W.length-1;i++){X+=W[i];x.fillRect(X,top+8,1,HH-16)}
 const d=new Date();x.font='500 12px '+F;x.fillStyle='#94a3b8';x.textAlign='right';x.fillText('S-Defender · xuất lúc '+pad(d.getHours())+':'+pad(d.getMinutes())+' '+pad(d.getDate())+'/'+pad(d.getMonth()+1)+'/'+d.getFullYear(),CW-P,CH-26);
 const sf=dvSel==='all'?'luy-ke':dvDay!=='all'?dvDay.split('/').reverse().join('-'):dvWk!=='all'?dvSel.replace('/','-')+'-tuan'+dvWk:dvSel.replace('/','-');
 const a=document.createElement('a');a.download='SDF-DT-dich-vu-'+sf+'.jpg';a.href=cv.toDataURL('image/jpeg',.95);document.body.appendChild(a);a.click();a.remove()
 }catch(e){alert('Không tạo được ảnh, vui lòng thử lại.')}b.disabled=false;lb.textContent=o}
$('dv-jpg').onclick=e=>{e.stopPropagation();dvJpg()};
$('dv-per').onchange=e=>{dvSel=e.target.value;dvWk='all';dvDay='all';renderDV()};$('dv-wk').onchange=e=>{dvWk=e.target.value;dvDay='all';renderDV()};$('dv-dy').onchange=e=>{dvDay=e.target.value;renderDV()};
$('pv-per').onchange=e=>{pvSel=e.target.value;renderPV()};
$('colAll').onclick=()=>{document.querySelectorAll('.card:has(>.card-head .cbtn)').forEach(c=>setCard(c,true,true))};
$('expAll').onclick=()=>{document.querySelectorAll('.card:has(>.card-head .cbtn)').forEach(c=>setCard(c,false,true));setTimeout(resizeCharts,30)};
async function withExpanded(fn){const was=[...document.querySelectorAll('.card.collapsed')];was.forEach(c=>c.classList.remove('collapsed'));resizeCharts();await new Promise(r=>setTimeout(r,250));try{return await fn()}finally{was.forEach(c=>c.classList.add('collapsed'))}}
const BUILD='__BUILD__';
let verShown=false;
async function latestVer(){try{const r=await fetch('version.json?t='+Date.now(),{cache:'no-store'});if(!r.ok)return null;const j=await r.json();return j.v||null}catch(e){return null}}
async function hardReload(v){try{await fetch(location.pathname+'?v='+encodeURIComponent(v||Date.now()),{cache:'reload'})}catch(e){}const u=new URL(location.href);u.searchParams.set('v',v||Date.now());location.replace(u.toString())}
async function checkVer(){if(verShown)return;const v=await latestVer();if(!v||v===BUILD)return;if(new URLSearchParams(location.search).get('v')===v)return;verShown=true;verPopup(v)}
function toast(t){const el=document.createElement('div');el.className='rtoast';el.textContent=t;document.body.appendChild(el);requestAnimationFrame(()=>el.classList.add('on'));setTimeout(()=>{el.classList.remove('on');setTimeout(()=>el.remove(),300)},2200)}
let rldBusy=false;
$('rld').onclick=async()=>{if(rldBusy)return;rldBusy=true;const b=$('rld');b.classList.add('spin');b.disabled=true;
 try{const v=await latestVer();if(v&&v!==BUILD){await hardReload(v);return}
  await Promise.race([Promise.all([check(),chkRev()]),new Promise(r=>setTimeout(r,12000))]);toast('Đã cập nhật số liệu mới nhất')}
 catch(e){toast('Chưa tải được, thử lại sau nhé')}finally{rldBusy=false;b.classList.remove('spin');b.disabled=false}};
function verPopup(v){const el=document.createElement('div');el.id='ver';el.className='ov';el.innerHTML='<div class="pop" role="dialog"><h3>Có phiên bản mới</h3><p>Giao diện dashboard vừa được cập nhật.</p><button id="verok">Tải lại để dùng bản mới</button> <button id="verno" class="ghost">Để sau</button></div>';document.body.appendChild(el);$('verok').onclick=e=>{e.target.disabled=true;e.target.textContent='Đang tải…';hardReload(v)};$('verno').onclick=()=>el.remove()}
function saveCache(){try{localStorage.setItem('sd_cache_v1',JSON.stringify({D,REV}))}catch(e){}}
const KEY='sd_snapshot_v2';
const sig=d=>JSON.stringify(d.tasks);
function diff(a,b){const out=[],m=new Map(a.map(t=>[t.name,t]));
 b.forEach(t=>{const o=m.get(t.name);if(!o){out.push('Đầu việc mới: '+t.name);return}m.delete(t.name);
  if(o.progress!==t.progress)out.push(`${t.name}: tiến độ ${o.progress==null?'–':o.progress+'%'} → ${t.progress==null?'–':t.progress+'%'}`);
  if(o.status!==t.status)out.push(`${t.name}: trạng thái ${o.status} → ${t.status}`);
  if(o.deadline!==t.deadline)out.push(`${t.name}: deadline ${o.deadline} → ${t.deadline}`);
  if((o.issue||'')!==(t.issue||''))out.push(`${t.name}: cập nhật vướng mắc`);
  if(o.owner!==t.owner||o.output!==t.output)out.push(`${t.name}: cập nhật thông tin`)});
 m.forEach(t=>out.push('Đã xóa: '+t.name));return out}
function popup(changes){const old=$('upd');if(old)old.remove();
 const el=document.createElement('div');el.id='upd';el.className='ov';
 el.innerHTML=`<div class="pop" role="dialog" aria-live="polite"><h3>Có cập nhật mới</h3><p>${new Date().toLocaleString('vi-VN')}</p><ul>${changes.slice(0,8).map(c=>'<li>'+esc(c)+'</li>').join('')}${changes.length>8?'<li>… và '+(changes.length-8)+' thay đổi khác</li>':''}</ul><button id="updok">Đã xem</button></div>`;
 document.body.appendChild(el);$('updok').onclick=()=>el.remove();el.onclick=e=>{if(e.target===el)el.remove()}}
async function check(){try{const nd=await fetchData();let old=null;try{old=JSON.parse(localStorage.getItem(KEY))}catch(e){}
 if(sig(nd)===sig(D)&&old&&sig(old)===sig(nd))return;
 const base=old||D,ch=diff(base.tasks,nd.tasks);
 const changed=sig(nd)!==sig(D);D=nd;if(changed){render();saveCache()}
 if(old&&ch.length)popup(ch);
 try{localStorage.setItem(KEY,JSON.stringify({tasks:nd.tasks}))}catch(e){}}catch(e){}}
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
try{const c=JSON.parse(localStorage.getItem('sd_cache_v1')||'null');if(c&&c.D&&Array.isArray(c.D.tasks)&&c.D.tasks.length){D=c.D;HAVE=true}if(c&&c.REV&&c.REV.T&&c.REV.T.length>2)REV=c.REV}catch(e){}
render();renderRev();initCollapse();check();checkVer();chkRev();setInterval(check,CFG.POLL_MS);setInterval(chkRev,CFG.REV_MS);setInterval(checkVer,CFG.VER_MS);window.addEventListener('focus',()=>{check();chkRev();checkVer()});window.addEventListener('online',()=>{check();chkRev()});document.addEventListener('visibilitychange',()=>{if(!document.hidden){check();checkVer()}});

(function(){const H='9f7f7b7bc9dca3b1115a783cc90f390847c2767a117a3b33d6527812803b2a68',f=document.getElementById('gform');if(!f)return;
 const norm=v=>v.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/gi,'d').toLowerCase().replace(/[^a-z0-9]/g,'');
 const sha=async t=>{const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(t));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')};
 const inp=document.getElementById('gans');setTimeout(()=>{try{inp.focus()}catch(x){}},300);
 f.onsubmit=async e=>{e.preventDefault();const v=norm(inp.value||'');let ok=false;
  try{ok=!!v&&((await sha('sdf-gate2|'+v))===H||(await sha('sdf-gate2|vnpt'+v))===H)}catch(x){}
  if(ok){try{localStorage.setItem('sd_gate_v2',H)}catch(x){}document.getElementById('gerr').textContent='';inp.blur();setTimeout(()=>{document.documentElement.classList.add('ok');setTimeout(()=>{try{render();renderRev();resizeCharts()}catch(x){}},30)},200)}
  else{f.classList.remove('shake');void f.offsetWidth;f.classList.add('shake');document.getElementById('gerr').textContent=v?'Chưa đúng, thử lại nhé!':'Bạn chưa nhập câu trả lời';inp.select()}};
})();

(function(){const H=document.documentElement,K='sd_view_v1',menu=$('st-menu'),btn=$('st-btn'),tip=$('st-tip');if(!btn)return;
 const set=(v,scroll)=>{H.classList.remove('v-rv','v-pr');if(v==='rv'||v==='pr')H.classList.add('v-'+v);menu.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));try{localStorage.setItem(K,v)}catch(e){}
  setTimeout(()=>{try{resizeCharts()}catch(e){}},60);if(scroll)window.scrollTo({top:0,behavior:'smooth'})};
 let v='all';try{v=localStorage.getItem(K)||'all'}catch(e){}set(v);
 btn.onclick=e=>{e.stopPropagation();btn.classList.remove('st-pop');void btn.offsetWidth;btn.classList.add('st-pop');tip.classList.remove('on');menu.classList.toggle('on')};
 menu.querySelectorAll('button').forEach(b=>b.onclick=e=>{e.stopPropagation();set(b.dataset.v,true);menu.classList.remove('on')});
 document.addEventListener('click',e=>{if(!menu.contains(e.target))menu.classList.remove('on')});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')menu.classList.remove('on')});
 const showTip=()=>{if(!H.classList.contains('ok')||H.classList.contains('touring'))return setTimeout(showTip,1500);if(menu.classList.contains('on'))return;tip.classList.add('on');setTimeout(()=>tip.classList.remove('on'),5000)};setTimeout(showTip,1500);
})();

(function(){const cv=document.createElement('canvas');cv.id='bgfx';cv.setAttribute('aria-hidden','true');document.body.prepend(cv);
 const ctx=cv.getContext('2d'),page=document.querySelector('.page'),RM=matchMedia('(prefers-reduced-motion: reduce)');
 const PAL=['#60a5fa','#818cf8','#a78bfa','#f472b6','#34d399','#fbbf24','#38bdf8'],EMO=['📈','✨','💰','⭐','📊','💎','🎯'],CH='0123456789%₫+↑▲.,';
 let FULL=false,W=0,H=0,dpr=1,cols=[],sp=[],em=[],zones=[],run=false,last=0;
 const rnd=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.floor(Math.random()*a.length)];
 function setup(){dpr=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);
  const r=page.getBoundingClientRect(),L=r.left-18,R=r.right+18;zones=[];if(L>70)zones.push([8,L]);if(W-R>70)zones.push([R,W-8]);
  FULL=!zones.length;if(FULL)zones=[[0,W]];run=!RM.matches;cv.classList.toggle('on',run);cols=[];sp=[];em=[];if(!run)return;
  zones.forEach(([a,b])=>{for(let x=a+20;x<b-8;x+=(FULL?96:64)){cols.push(mk(x,true))}const n=Math.round((b-a)*H/16000);for(let i=0;i<n;i++)sp.push({x:rnd(a+6,b-6),y:rnd(0,H),r:rnd(2,4.5),p:rnd(0,6.28),s:rnd(.6,1.6),c:pick(PAL)});const m=FULL?Math.max(2,Math.round((b-a)*H/140000)):Math.max(2,Math.round((b-a)*H/60000));for(let i=0;i<m;i++)em.push({x:rnd(a+20,b-20),y:rnd(0,H),v:rnd(10,22),e:pick(EMO),w:rnd(0,6.28),z:rnd(18,26)})})}
 function mk(x,init){const n=Math.floor(rnd(3,7));return{x,y:init?rnd(-H,H):rnd(-260,-40),v:rnd(18,40),c:pick(PAL),s:Math.round(rnd(12,17)),ch:Array.from({length:n},()=>pick(CH)),t:0}}
 function star(x,y,r){ctx.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,rr=i%2?r*.38:r;ctx.lineTo(x+Math.cos(a)*rr,y+Math.sin(a)*rr)}ctx.closePath();ctx.fill()}
 function frame(t){requestAnimationFrame(frame);if(!run||document.hidden)return;if(t-last<33)return;const dt=Math.min(.1,(t-last)/1000);last=t;
  ctx.clearRect(0,0,W,H);cv.style.opacity=FULL?.55:1;ctx.textAlign='center';ctx.textBaseline='middle';
  cols.forEach((c,ci)=>{c.y+=c.v*dt;c.t+=dt;if(c.t>.35){c.t=0;c.ch[Math.floor(Math.random()*c.ch.length)]=pick(CH)}
   ctx.font='700 '+c.s+'px ui-monospace,SFMono-Regular,Menlo,monospace';const step=c.s+5;
   for(let i=0;i<c.ch.length;i++){const y=c.y-i*step;if(y<-20||y>H+20)continue;ctx.globalAlpha=i===0?.32:Math.max(0,.22-i*.035);ctx.fillStyle=c.c;ctx.fillText(c.ch[i],c.x,y)}
   if(c.y-c.ch.length*step>H+20)cols[ci]=mk(c.x,false)});
  sp.forEach(p=>{p.p+=dt*p.s*2.2;ctx.globalAlpha=.35+.5*Math.max(0,Math.sin(p.p));ctx.fillStyle=p.c;star(p.x,p.y,p.r*(.8+.4*Math.sin(p.p)));p.y-=dt*6;if(p.y<-10)p.y=H+10});
  ctx.font='22px "Segoe UI Emoji","Apple Color Emoji","Noto Color Emoji",sans-serif';em.forEach(o=>{o.y-=o.v*dt;o.w+=dt*1.3;if(o.y<-30){o.y=H+30;o.e=pick(EMO)}ctx.globalAlpha=.75;ctx.font=Math.round(o.z)+'px "Segoe UI Emoji","Apple Color Emoji","Noto Color Emoji",sans-serif';ctx.fillText(o.e,o.x+Math.sin(o.w)*10,o.y)});
  ctx.globalAlpha=1}
 let to;addEventListener('resize',()=>{clearTimeout(to);to=setTimeout(setup,150)});RM.addEventListener&&RM.addEventListener('change',setup);
 setup();requestAnimationFrame(frame);
})();

/* ---- Hướng dẫn lần đầu (nhân vật SDF) ---- */
(function(){const H=document.documentElement,K='sd_tour_v1',T=$('tour');if(!T)return;
 const box=T.querySelector('.t-box'),hole=T.querySelector('.t-hole'),nEl=T.querySelector('.t-n'),dots=T.querySelector('.t-dots'),hEl=T.querySelector('.t-h'),pEl=T.querySelector('.t-p'),prev=T.querySelector('.t-prev'),next=T.querySelector('.t-next'),skip=T.querySelector('.t-skip');
 const lg=document.querySelector('.chibi-logo svg');if(lg)T.querySelector('.t-mas').appendChild(lg.cloneNode(true));
 const S=[
  {h:'Chào bạn! 👋',p:'Tớ là SDF – bạn đồng hành của dashboard VNPT S-Defender. Đi một vòng với tớ chưa tới 1 phút để biết mỗi mục dùng làm gì nhé!'},
  {t:'.topbar .tb-pills',h:'Thông tin báo cáo',p:'Người phụ trách, tuần báo cáo, đơn vị và trạng thái chung. Dòng chấm xanh cho biết lần cuối đồng bộ số liệu từ Google Sheet.'},
  {t:'#jpg',h:'Xuất ảnh JPG',p:'Chọn phần muốn chụp thành ảnh: báo cáo tuần A4, tổng quan, doanh thu, tiến độ… để gửi nhanh qua Zalo/Telegram.'},
  {t:'#rld',h:'Tải lại',p:'Lấy ngay số liệu mới nhất. Khi có phiên bản web mới, nút này cũng tự cập nhật giúp bạn.'},
  {t:'#pdf',h:'Xuất PDF',p:'Lưu toàn bộ dashboard thành file PDF để in hoặc đính kèm email.'},
  {t:'.tabs',h:'Thanh mục',p:'Bấm để nhảy nhanh tới từng phần: Tổng quan, Doanh thu, Báo cáo ngày, Báo cáo tuần… Trên điện thoại thì vuốt ngang để xem thêm.'},
  {t:'#rv-kpis',fb:'#g-rv',h:'Sản lượng & doanh thu',p:'Các ô số chính: doanh thu gói cước, sản lượng lũy kế và tháng hiện tại, kèm so sánh với tháng trước.'},
  {t:'#dr-card',h:'Báo cáo SL-DT ngày',p:'Chọn ngày để xem sản lượng, doanh thu từng gói, cộng dồn tháng và năm. Nút JPG xuất ảnh báo cáo ngày.'},
  {t:'#tab-wk',h:'Báo cáo tuần',p:'Một chạm là có ảnh A4 tổng hợp cả trang: tiến độ công việc và biểu đồ doanh thu, sản lượng.'},
  {t:'#kpis',fb:'#g-pr',h:'Tiến độ công việc',p:'Số đầu việc hoàn thành, đang triển khai, rủi ro và tỉ lệ hoàn thành. Kéo xuống dưới để xem tiến độ từng việc.'},
  {t:'#g-dt .card-head',h:'Danh sách chi tiết',p:'Bấm “Hiện” để mở bảng đầy đủ: phụ trách, deadline và kết quả của từng đầu việc.'},
  {t:'#st-btn',h:'Ngôi sao chế độ xem ⭐',p:'Chạm vào ngôi sao để chọn chỉ xem doanh thu, chỉ xem tiến độ hoặc xem tất cả. Muốn xem lại hướng dẫn này thì cũng bấm vào đây nhé!'},
  {h:'Sẵn sàng rồi! 🎉',p:'Vậy là xong một vòng. Chúc bạn làm việc hiệu quả với S-Defender!'}];
 let L=[],k=0,on=false;
 const vis=el=>{if(!el)return false;const r=el.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(el).visibility!=='hidden'};
 const pick=s=>{if(!s.t)return null;let el=document.querySelector(s.t);if(!vis(el)&&s.fb)el=document.querySelector(s.fb);return vis(el)?el:null};
 function place(){if(!on)return;const s=L[k],el=s.el,vw=innerWidth,vh=innerHeight,pad=8,m=window.matchMedia('(max-width:640px)').matches;
  box.classList.remove('up','dn');box.style.setProperty('--ad','none');
  if(!el){hole.classList.add('none');const bw=box.offsetWidth,bh=box.offsetHeight;box.style.left=Math.max(12,(vw-bw)/2)+'px';box.style.top=Math.max(12,(vh-bh)/2)+'px';return}
  hole.classList.remove('none');const r=el.getBoundingClientRect();const top=Math.max(6,r.top-pad),bot=Math.min(vh-6,r.bottom+pad,top+Math.max(120,vh*.5));
  const lft=Math.max(6,r.left-pad),rgt=Math.min(vw-6,r.right+pad);
  Object.assign(hole.style,{left:lft+'px',top:top+'px',width:(rgt-lft)+'px',height:Math.max(0,bot-top)+'px'});
  const bw=box.offsetWidth,bh=box.offsetHeight,gap=14;let y,cls;
  if(bot+gap+bh<vh-8){y=bot+gap;cls='up'}else if(top-gap-bh>8){y=top-gap-bh;cls='dn'}else{y=vh-bh-12;cls=''}
  const cx=(lft+rgt)/2;let x=m?12:Math.min(vw-bw-12,Math.max(12,cx-bw/2));
  box.style.left=x+'px';box.style.top=y+'px';if(cls){box.classList.add(cls);box.style.setProperty('--ad','block');box.style.setProperty('--ax',Math.min(bw-22,Math.max(22,cx-x))+'px')}}
 function go(i){k=Math.max(0,Math.min(L.length-1,i));const s=L[k];
  nEl.textContent=(k+1)+'/'+L.length;dots.innerHTML=L.map((_,j)=>'<i class="'+(j===k?'on':j<k?'dn':'')+'"></i>').join('');
  hEl.textContent=s.h;pEl.textContent=s.p;prev.hidden=k===0;next.textContent=k===L.length-1?'Bắt đầu thôi!':'Tiếp →';skip.style.visibility=k===L.length-1?'hidden':'visible';
  if(s.el){const r=s.el.getBoundingClientRect();if(r.top<70||r.bottom>innerHeight-220){const y=scrollY+r.top-Math.max(80,(innerHeight-Math.min(r.height,innerHeight*.5))/2-90);window.scrollTo({top:Math.max(0,y),behavior:'smooth'});setTimeout(place,420)}}
  place();setTimeout(place,60);next.focus({preventScroll:true})}
 function start(){if(on)return;$('st-menu')&&$('st-menu').classList.remove('on');L=S.map(s=>Object.assign({},s,{el:pick(s)})).filter(s=>!s.t||s.el);if(!L.length)return;on=true;H.classList.add('touring');T.classList.add('on');go(0)}
 function end(){on=false;T.classList.remove('on');H.classList.remove('touring');try{localStorage.setItem(K,'1')}catch(e){}}
 next.onclick=()=>{k>=L.length-1?end():go(k+1)};prev.onclick=()=>go(k-1);skip.onclick=end;
 T.querySelector('.t-catch').onclick=()=>{box.animate([{transform:'scale(1)'},{transform:'scale(1.03)'},{transform:'scale(1)'}],{duration:220})};
 document.addEventListener('keydown',e=>{if(!on)return;if(e.key==='Escape')end();else if(e.key==='ArrowRight'||e.key==='Enter'){e.preventDefault();next.click()}else if(e.key==='ArrowLeft'&&k>0)go(k-1)});
 addEventListener('resize',()=>place());addEventListener('scroll',()=>{if(on)requestAnimationFrame(place)},{passive:true});
 window.sdTour=start;
 const tb=$('st-tour');if(tb)tb.onclick=e=>{e.stopPropagation();$('st-menu').classList.remove('on');setTimeout(start,150)};
 const auto=()=>{let seen=false;try{seen=!!localStorage.getItem(K)}catch(e){}if(seen)return;if(!H.classList.contains('ok'))return setTimeout(auto,800);setTimeout(start,1200)};
 if(!/[?&](bot|notour)=/.test(location.search))auto();
})();
</script></body></html>'''
import time
B=str(int(time.time()))
open('index.html','w').write(html.replace('__DATA__',json.dumps(data,ensure_ascii=False)).replace('__REV__',json.dumps(json.load(open('rev.json')),ensure_ascii=False)).replace('__BUILD__',B))
json.dump({'v':B},open('version.json','w'))


