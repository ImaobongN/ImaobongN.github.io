---
title: Pre-Trained Model Decision Matrix
---
<style>
.pm{font-family:system-ui,sans-serif;line-height:1.6;color:#1b2a3a;background:#f5f8fc;padding:clamp(12px,3vw,28px);border-radius:16px}
.pm *{box-sizing:border-box}
.pm h1,.pm h2,.pm h3{color:#173b62;margin:0 0 8px}.pm h2{margin-top:40px;font-size:1.4rem}.pm h3{font-size:1.05rem}
.pm p{margin:6px 0 12px}.pm a{color:#14569b}.pm .small{font-size:13px;color:#43566b}
.pm-hero{background:linear-gradient(120deg,#173b62,#1f6f74);color:#fff;padding:26px;border-radius:14px}
.pm-hero h1{color:#fff;font-size:clamp(26px,4vw,38px)}.pm-hero p{color:#e3eef8;margin:6px 0 0}.pm-hero a{color:#dbeafe}
.pm-nav{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0;position:sticky;top:0;z-index:5;background:#f5f8fc;padding:8px 0}
.pm-nav a{background:#e0edfa;padding:7px 12px;border-radius:20px;text-decoration:none;font-size:14px}
.pm-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:14px}
.pm-card{background:#fff;border:1px solid #d5e0ed;border-radius:12px;padding:16px}
.pm-big{font-size:28px;line-height:1}
.pm-lab{background:#fff;border:1px solid #d5e0ed;padding:18px;border-radius:14px;margin:14px 0}
.pm button{background:#e0edfa;color:#173b62;border:0;border-radius:8px;padding:10px 14px;cursor:pointer;font:inherit;min-height:44px}
.pm button[aria-pressed="true"],.pm button[aria-selected="true"]{background:#1f6f74;color:#fff}
.pm button:focus-visible,.pm summary:focus-visible,.pm input:focus-visible{outline:3px solid #e19a28;outline-offset:3px}
.pm-tools{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
/* matrix */
.pm-scroll{overflow-x:auto}
.pm table{width:100%;border-collapse:collapse;background:#fff;font-size:14px;min-width:640px}
.pm th,.pm td{padding:10px;border-bottom:1px solid #e3eaf2;text-align:left}
.pm th{background:#e0edfa;color:#173b62}
.pm td small{display:block;color:#43566b;font-size:12px}
.pm tbody tr{cursor:pointer;transition:background .2s}.pm tbody tr:hover,.pm tbody tr.sel{background:#eef6f5}
.pm tr[hidden]{display:none}
.pm .dom{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:12px;color:#fff;margin-right:4px}
.pm .nlp{background:#6d4bc4}.pm .cv{background:#1f7a8c}.pm .tab{background:#b06a12}
.pm-detail{background:#f0f7f6;border-left:5px solid #1f6f74;border-radius:8px;padding:14px;margin-top:12px}
/* ranking */
.pm-sl{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:10px 20px;margin:10px 0}
.pm-sl label{font-weight:600;font-size:14px}.pm-sl input{width:100%;accent-color:#1f6f74}
.pm-rank{margin-top:10px}
.pm-row{display:grid;grid-template-columns:170px 1fr 44px;gap:10px;align-items:center;margin:6px 0;font-size:14px}
.pm-bar{height:16px;background:#e3eaf2;border-radius:8px;overflow:hidden}
.pm-bar span{display:block;height:100%;border-radius:8px;transition:width .5s ease}
.pm-win{font-weight:700}
/* game */
.pm-q{font-size:1.1rem;font-weight:700;margin:6px 0 12px}
.pm-opts{display:flex;flex-wrap:wrap;gap:8px}
.pm button.right{background:#2f8f5b;color:#fff}.pm button.wrong{background:#c8553d;color:#fff}
.pm-fb{min-height:1.6em;margin-top:10px}
.pm-prog{height:8px;background:#e3eaf2;border-radius:6px;overflow:hidden;margin-bottom:12px}.pm-prog span{display:block;height:100%;background:#e19a28;transition:width .4s}
/* flip cards */
.pm-flip{perspective:800px;background:none;border:0;padding:0;text-align:left;width:100%;min-height:150px}
.pm-flip .in{position:relative;width:100%;height:100%;min-height:150px;transition:transform .5s;transform-style:preserve-3d}
.pm-flip.on .in{transform:rotateY(180deg)}
.pm-flip .f,.pm-flip .b{position:absolute;inset:0;backface-visibility:hidden;border-radius:12px;padding:16px;display:flex;flex-direction:column;justify-content:center}
.pm-flip .f{background:#173b62;color:#fff;font-weight:700;font-size:1.05rem}.pm-flip .f small{color:#cfe0f2;font-weight:400;margin-top:6px}
.pm-flip .b{background:#fff;border:1px solid #d5e0ed;color:#1b2a3a;transform:rotateY(180deg);font-size:15px}
.pm details{background:#fff;border:1px solid #d5e0ed;border-radius:10px;padding:12px;margin:8px 0}
.pm summary{cursor:pointer;font-weight:700;color:#173b62}
.pm ol{font-size:14px;padding-left:20px}
.pm-note{border-left:5px solid #b06a12;background:#fff7e8;padding:14px;border-radius:8px;color:#56380e}
@media(max-width:560px){.pm-row{grid-template-columns:110px 1fr 38px;font-size:13px}}
@media(prefers-reduced-motion:reduce){.pm *{transition:none!important}}
/* ---- motion ---- */
.pm-hero{position:relative;overflow:hidden;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:16px;align-items:center}
.pm-hero>*{position:relative;z-index:1}
.pm-dots{position:absolute!important;inset:0;z-index:0!important;pointer-events:none}
.pm-dots i{position:absolute;bottom:-20px;width:8px;height:8px;border-radius:50%;background:#7fd6cf;opacity:.5;animation:pmRise linear infinite}
@keyframes pmRise{to{transform:translateY(-320px) scale(.4);opacity:0}}
.pm-type{display:inline-block;min-width:9ch;border-right:3px solid #7fd6cf;padding-right:4px;color:#ffe08a;font-weight:700;animation:pmCaret .8s step-end infinite}
@keyframes pmCaret{50%{border-color:transparent}}
.pm-scale{width:100%;max-width:260px;justify-self:center}
.pm-beam{transform-origin:130px 60px;animation:pmTilt 4s ease-in-out infinite}
.pm-panL{animation:pmPanL 4s ease-in-out infinite}.pm-panR{animation:pmPanR 4s ease-in-out infinite}
@keyframes pmTilt{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes pmPanL{0%,100%{transform:translateY(11px)}50%{transform:translateY(-11px)}}
@keyframes pmPanR{0%,100%{transform:translateY(-11px)}50%{transform:translateY(11px)}}
.pm-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,130px),1fr));gap:10px;margin:6px 0 4px}
.pm-stat{background:#fff;border:1px solid #d5e0ed;border-radius:12px;padding:12px;text-align:center}
.pm-stat b{display:block;font-size:30px;color:#1f6f74;line-height:1.1}
.pm-reveal{opacity:0;transform:translateY(28px);transition:opacity .7s ease,transform .7s ease}
.pm-reveal.in{opacity:1;transform:none}
.pm-card{transition:transform .25s ease,box-shadow .25s ease}
.pm-card:hover{transform:translateY(-5px) rotate(-.5deg);box-shadow:0 10px 22px rgba(23,59,98,.14)}
.pm-card:hover .pm-big{animation:pmWiggle .6s ease}
@keyframes pmWiggle{25%{transform:rotate(-14deg) scale(1.2)}75%{transform:rotate(10deg) scale(1.2)}}
.pm tbody tr.pop{animation:pmPop .45s ease both}
@keyframes pmPop{from{opacity:0;transform:translateX(-18px)}to{opacity:1;transform:none}}
.pm-win span:first-child{display:inline-block;animation:pmBounce 1.2s ease infinite}
@keyframes pmBounce{0%,100%{transform:translateY(0)}40%{transform:translateY(-5px)}}
.pm-row{transition:transform .5s ease}
.pm-shake{animation:pmShake .45s ease}
@keyframes pmShake{20%,60%{transform:translateX(-7px)}40%,80%{transform:translateX(7px)}}
.pm-confetti{position:fixed;top:0;left:0;width:10px;height:14px;pointer-events:none;z-index:9999;border-radius:2px}
/* race */
.pm-track{position:relative;background:repeating-linear-gradient(90deg,#3b4a5c 0 30px,#334252 30px 60px);border-radius:10px;padding:8px 52px 8px 8px;margin:8px 0}
.pm-track:after{content:"🏁";position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:24px}
.pm-lane{position:relative;height:46px;border-bottom:2px dashed #6b7f95}
.pm-lane:last-child{border-bottom:0}
.pm-car{position:absolute;left:0;top:50%;transform:translate(0,-50%);display:flex;align-items:center;gap:6px;white-space:nowrap;color:#fff;font-weight:700;font-size:13px}
.pm-car .e{font-size:26px;display:inline-block;transform:scaleX(-1)}
.pm-car.go .e{animation:pmVroom .25s linear infinite}
@keyframes pmVroom{50%{transform:scaleX(-1) translateY(-2px)}}
.pm-time{position:absolute;right:calc(100% + 10px);color:#ffe08a;font-size:14px}
@media(max-width:640px){.pm-hero{grid-template-columns:1fr}.pm-scale{max-width:200px}}
@media(prefers-reduced-motion:reduce){.pm *,.pm *:before,.pm *:after{animation:none!important;transition:none!important}.pm-reveal{opacity:1;transform:none}.pm-dots{display:none}}
</style>
<div class="pm" markdown="0">

<div class="pm-hero">
<div class="pm-dots" aria-hidden="true"></div>
<div>
<p>AIML-501 · Portfolio Artifact 11</p>
<h1>Pick the Right Pre-Trained Model</h1>
<p>Should it be <span class="pm-type" id="pm-type">smaller?</span></p>
<p>10 models. 3 domains. Every choice is a balancing act.</p>
<p><a href="../../">← Back to Portfolio</a></p>
</div>
<svg class="pm-scale" viewBox="0 0 260 200" role="img" aria-label="A balance scale tipping between accuracy and speed">
<rect x="122" y="60" width="16" height="118" rx="6" fill="#cfe7ef"/>
<rect x="80" y="176" width="100" height="12" rx="6" fill="#cfe7ef"/>
<circle cx="130" cy="60" r="10" fill="#ffe08a"/>
<g class="pm-beam"><rect x="40" y="55" width="180" height="10" rx="5" fill="#ffffff"/></g>
<g class="pm-panL"><line x1="50" y1="60" x2="30" y2="118" stroke="#cfe7ef" stroke-width="2"/><line x1="50" y1="60" x2="70" y2="118" stroke="#cfe7ef" stroke-width="2"/><path d="M20 118h60a30 14 0 0 1-60 0z" fill="#7fd6cf"/><text x="50" y="112" text-anchor="middle" font-size="22">🎯</text><text x="50" y="150" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">Accuracy</text></g>
<g class="pm-panR"><line x1="210" y1="60" x2="190" y2="118" stroke="#cfe7ef" stroke-width="2"/><line x1="210" y1="60" x2="230" y2="118" stroke="#cfe7ef" stroke-width="2"/><path d="M180 118h60a30 14 0 0 1-60 0z" fill="#ffe08a"/><text x="210" y="112" text-anchor="middle" font-size="22">⚡</text><text x="210" y="150" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">Speed</text></g>
</svg>
</div>

<nav class="pm-nav" aria-label="Sections"><a href="#pm-intro">Why it matters</a><a href="#pm-matrix">Matrix</a><a href="#pm-race">Race</a><a href="#pm-mix">Build your mix</a><a href="#pm-game">Play</a><a href="#pm-analysis">Recommendations</a><a href="#pm-end">Takeaways</a></nav>

<div class="pm-stats" aria-label="At a glance">
<div class="pm-stat"><b data-n="10">10</b>models compared</div>
<div class="pm-stat"><b data-n="3">3</b>AI domains</div>
<div class="pm-stat"><b data-n="95" data-s="×">95×</b>compute for +7% accuracy</div>
<div class="pm-stat"><b data-n="11">11</b>cited sources</div>
</div>

<h2 id="pm-intro">Why it matters</h2>
<p>Every model trades off <strong>size</strong>, <strong>accuracy</strong> and <strong>speed</strong>. In real products, <strong>explainability</strong> matters too: can you show <em>why</em> it gave that answer?</p>
<div class="pm-grid">
<div class="pm-card"><div class="pm-big">📦</div><h3>Size</h3>Phone, laptop, GPU or cloud only?</div>
<div class="pm-card"><div class="pm-big">🎯</div><h3>Accuracy</h3>How well it scores on standard tests.</div>
<div class="pm-card"><div class="pm-big">⚡</div><h3>Speed</h3>Fast enough for real time?</div>
<div class="pm-card"><div class="pm-big">🔍</div><h3>Explainability</h3>Can a reviewer trace the decision?</div>
</div>
<details><summary>How I built this (methodology)</summary>
<p><strong>1. Select:</strong> 10 popular models, a small and a large option in each domain. <strong>2. Collect:</strong> figures from original papers, official model cards and docs, plus Artificial Analysis for API speed. <strong>3. Rate:</strong> 🟢 strong, 🟡 moderate, 🔴 weak, compared only within the same domain.</p>
<p class="small">≈ sizes are my estimates (parameters × bytes per weight). Speed figures come from different hardware, so compare within a domain. XGBoost and LightGBM aren't pre-trained; they're the baseline that pre-trained TabPFN is measured against.</p>
</details>

<h2 id="pm-matrix">The decision matrix</h2>
<p class="small">🟢 Strong · 🟡 Moderate · 🔴 Weak or costly. <strong>Tap a row</strong> for details.</p>
<div class="pm-tools" role="group" aria-label="Filter by domain">
<button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="nlp" aria-pressed="false">📝 Text</button><button type="button" data-f="cv" aria-pressed="false">🖼️ Images</button><button type="button" data-f="tab" aria-pressed="false">📊 Tables</button>
</div>
<div class="pm-scroll"><table id="pm-table">
<thead><tr><th>Model</th><th>📦 Size</th><th>🎯 Accuracy</th><th>⚡ Speed</th><th>🔍 Explain</th></tr></thead>
<tbody>
<tr data-d="nlp" data-i="0" tabindex="0"><td><span class="dom nlp">Text</span><strong>DistilBERT</strong></td><td>🟢<small>66M params</small></td><td>🟡<small>97% of BERT</small></td><td>🟢<small>60% faster than BERT</small></td><td>🟡<small>SHAP, attention</small></td></tr>
<tr data-d="nlp" data-i="1" tabindex="0"><td><span class="dom nlp">Text</span><strong>BERT-base</strong></td><td>🟡<small>110M params</small></td><td>🟢<small>GLUE 79.5</small></td><td>🟡<small>baseline</small></td><td>🟡<small>SHAP, attention</small></td></tr>
<tr data-d="nlp" data-i="2" tabindex="0"><td><span class="dom nlp">GenAI</span><strong>Llama 3.1 8B</strong></td><td>🔴<small>8B params</small></td><td>🟡<small>MMLU 69.4</small></td><td>🟡<small>needs a GPU</small></td><td>🟡<small>open weights</small></td></tr>
<tr data-d="nlp" data-i="3" tabindex="0"><td><span class="dom nlp">GenAI</span><strong>GPT-4o (API)</strong></td><td>🔴<small>cloud only</small></td><td>🟢<small>MMLU 88.7</small></td><td>🟡<small>~1.4–1.9 s first token</small></td><td>🔴<small>closed box</small></td></tr>
<tr data-d="cv" data-i="4" tabindex="0"><td><span class="dom cv">Vision</span><strong>MobileNetV3-L</strong></td><td>🟢<small>5.4M params</small></td><td>🟡<small>75.2% top-1</small></td><td>🟢<small>51 ms on a phone</small></td><td>🟡<small>Grad-CAM</small></td></tr>
<tr data-d="cv" data-i="5" tabindex="0"><td><span class="dom cv">Vision</span><strong>EfficientNet-B0</strong></td><td>🟢<small>5.3M params</small></td><td>🟢<small>77.1% top-1</small></td><td>🟢<small>0.39 GFLOPs</small></td><td>🟡<small>Grad-CAM</small></td></tr>
<tr data-d="cv" data-i="6" tabindex="0"><td><span class="dom cv">Vision</span><strong>EfficientNet-B7</strong></td><td>🔴<small>66M params</small></td><td>🟢<small>84.3% top-1</small></td><td>🔴<small>37 GFLOPs</small></td><td>🟡<small>Grad-CAM</small></td></tr>
<tr data-d="tab" data-i="7" tabindex="0"><td><span class="dom tab">Tabular</span><strong>XGBoost</strong></td><td>🟢<small>KB–MB</small></td><td>🟢<small>top on tabular</small></td><td>🟢<small>fast on CPU</small></td><td>🟢<small>exact SHAP</small></td></tr>
<tr data-d="tab" data-i="8" tabindex="0"><td><span class="dom tab">Tabular</span><strong>LightGBM</strong></td><td>🟢<small>KB–MB</small></td><td>🟢<small>≈ XGBoost</small></td><td>🟢<small>up to 20× faster training</small></td><td>🟢<small>exact SHAP</small></td></tr>
<tr data-d="tab" data-i="9" tabindex="0"><td><span class="dom tab">Tabular</span><strong>TabPFN v2</strong></td><td>🟡<small>grows with data</small></td><td>🟢<small>beats tuned baselines*</small></td><td>🟡<small>no training, GPU</small></td><td>🟡<small>SHAP</small></td></tr>
</tbody></table></div>
<p class="small">*On datasets up to 10,000 rows.</p>
<div class="pm-detail" id="pm-detail" aria-live="polite"><strong>👆 Tap any model</strong> to see its full numbers and best use.</div>

<h2 id="pm-race">🏎️ Speed race</h2>
<div class="pm-lab">
<p>Same job, different engines. Press start and watch how compute cost turns into wait time.</p>
<div class="pm-tools" role="group" aria-label="Race" id="pm-rsel">
<button type="button" data-v="cv" aria-pressed="true">🖼️ Vision</button><button type="button" data-v="nlp" aria-pressed="false">📝 Text</button>
</div>
<div class="pm-track" id="pm-track"></div>
<div class="pm-tools"><button type="button" id="pm-go">🚦 Start race</button></div>
<p class="small" id="pm-rnote" aria-live="polite"></p>
</div>

<h2 id="pm-mix">🎚️ Build your priority mix</h2>
<div class="pm-lab">
<p>Drag the sliders to say what matters to <em>you</em>. The ranking updates live.</p>
<div class="pm-tools" role="group" aria-label="Domain for ranking" id="pm-rdom">
<button type="button" data-v="all" aria-pressed="true">All</button><button type="button" data-v="nlp" aria-pressed="false">📝 Text</button><button type="button" data-v="cv" aria-pressed="false">🖼️ Images</button><button type="button" data-v="tab" aria-pressed="false">📊 Tables</button>
</div>
<div class="pm-sl">
<div><label for="w0">📦 Small size: <output id="o0">3</output></label><input id="w0" type="range" min="0" max="5" value="3"></div>
<div><label for="w1">🎯 Accuracy: <output id="o1">3</output></label><input id="w1" type="range" min="0" max="5" value="3"></div>
<div><label for="w2">⚡ Speed: <output id="o2">3</output></label><input id="w2" type="range" min="0" max="5" value="3"></div>
<div><label for="w3">🔍 Explainability: <output id="o3">3</output></label><input id="w3" type="range" min="0" max="5" value="3"></div>
</div>
<div class="pm-tools"><button type="button" data-p="1,1,5,0">📱 Phone app</button><button type="button" data-p="0,5,0,1">🏆 Max accuracy</button><button type="button" data-p="1,3,1,5">🏦 Regulated</button><button type="button" data-p="3,3,3,3">↺ Reset</button></div>
<div class="pm-rank" id="pm-rank" aria-live="polite"></div>
<noscript><p>Turn on JavaScript to use the sliders. The matrix above has the same ratings.</p></noscript>
</div>

<h2 id="pm-game">🎮 Play: which model would you pick?</h2>
<div class="pm-lab" id="pm-gamebox">
<div class="pm-prog"><span id="pm-prog" style="width:0"></span></div>
<p class="small" id="pm-step">Scenario 1 of 5</p>
<p class="pm-q" id="pm-q"></p>
<div class="pm-opts" id="pm-opts"></div>
<p class="pm-fb" id="pm-fb" aria-live="polite"></p>
<div class="pm-tools"><button type="button" id="pm-next" hidden>Next ➜</button></div>
</div>

<h2 id="pm-analysis">Recommendations by domain</h2>
<div class="pm-lab">
<div class="pm-tools" role="tablist" aria-label="Domain">
<button type="button" role="tab" aria-selected="true" data-t="a">📝 Text &amp; GenAI</button><button type="button" role="tab" aria-selected="false" data-t="b">🖼️ Vision</button><button type="button" role="tab" aria-selected="false" data-t="c">📊 Tabular</button>
</div>
<div data-panel="a"><p><strong>Trade-off:</strong> DistilBERT is fast and light but can't write text. Llama runs privately but needs a GPU. GPT-4o scores highest but is a closed box with per-token costs.</p>
<div class="pm-grid"><div class="pm-card">📨 <strong>Sorting emails or tickets</strong><br>→ DistilBERT</div><div class="pm-card">❓ <strong>Accurate Q&amp;A on documents</strong><br>→ BERT-base</div><div class="pm-card">🔒 <strong>Private chat on internal data</strong><br>→ Llama 3.1 8B</div><div class="pm-card">✍️ <strong>Prototypes and creative writing</strong><br>→ GPT-4o-class API + human review</div></div></div>
<div data-panel="b" hidden><p><strong>Trade-off:</strong> B7 gains 7 accuracy points over B0 but costs about 95× the compute. All three support Grad-CAM heatmaps.</p>
<div class="pm-grid"><div class="pm-card">📱 <strong>Phone or embedded camera</strong><br>→ MobileNetV3</div><div class="pm-card">🖥️ <strong>General image classification</strong><br>→ EfficientNet-B0</div><div class="pm-card">🔬 <strong>Offline, accuracy-critical inspection</strong><br>→ EfficientNet-B7</div></div></div>
<div data-panel="c" hidden><p><strong>Trade-off:</strong> boosted trees are fast, small and fully explainable. TabPFN needs no training but tops out around 10,000 rows.</p>
<div class="pm-grid"><div class="pm-card">⚙️ <strong>Everyday production model</strong><br>→ LightGBM</div><div class="pm-card">🏦 <strong>Decisions you must explain</strong><br>→ XGBoost + SHAP</div><div class="pm-card">🧪 <strong>Small dataset, need it today</strong><br>→ TabPFN v2</div></div></div>
</div>
<div class="pm-note">🚗 <strong>From my field:</strong> an in-car camera reading warning lights → MobileNetV3 (fits the hardware). Predicting part failures for an ISO 26262 safety review → LightGBM + SHAP (traceable reasons).</div>

<h2 id="pm-end">Takeaways <span class="small">(tap to flip)</span></h2>
<div class="pm-grid">
<button type="button" class="pm-flip"><div class="in"><div class="f">📉 Bigger ≠ better<small>Tap to reveal</small></div><div class="b">B7 is 7 points more accurate than B0 for ~95× the compute.</div></div></button>
<button type="button" class="pm-flip"><div class="in"><div class="f">🧭 Domain sets the default<small>Tap to reveal</small></div><div class="b">Transformers for text, light CNNs for edge vision, trees for tables.</div></div></button>
<button type="button" class="pm-flip"><div class="in"><div class="f">🔍 Explainability is a feature<small>Tap to reveal</small></div><div class="b">The more opaque the model, the more testing and human review it needs.</div></div></button>
<button type="button" class="pm-flip"><div class="in"><div class="f">🌱 Start small<small>Tap to reveal</small></div><div class="b">Use the smallest model that meets the need. Scale up only when the gap is proven.</div></div></button>
</div>

<h2>💭 Reflection</h2>
<div class="pm-card">I used to assume the biggest model was the safest pick. The numbers showed otherwise: most of my scenarios were best served by a small, fast model I could explain. In automotive work, where hardware budgets and safety evidence both matter, this gives me a repeatable way to justify a model choice.</div>

<details><summary>📚 Sources (11)</summary>
<ol>
<li>Sanh et al. (2019). <a href="https://arxiv.org/abs/1910.01108">DistilBERT, a distilled version of BERT</a>. arXiv.</li>
<li>Meta (2024). <a href="https://huggingface.co/unsloth/Llama-3.1-8B">Llama 3.1 8B model card</a>. Hugging Face.</li>
<li>OpenAI (2024). <a href="https://github.com/openai/simple-evals">simple-evals results</a>. GitHub.</li>
<li>Artificial Analysis (2026). <a href="https://artificialanalysis.ai/models/gpt-4o/providers">GPT-4o API performance</a>.</li>
<li>Howard et al. (2019). <a href="https://arxiv.org/abs/1905.02244">Searching for MobileNetV3</a>. ICCV.</li>
<li>Tan &amp; Le (2019). <a href="https://arxiv.org/abs/1905.11946">EfficientNet</a>. ICML.</li>
<li>PyTorch (2026). <a href="https://docs.pytorch.org/vision/stable/models.html">torchvision pre-trained weights</a>.</li>
<li>Grinsztajn et al. (2022). <a href="https://arxiv.org/abs/2207.08815">Why do tree-based models still outperform deep learning on tabular data?</a> NeurIPS.</li>
<li>Ke et al. (2017). <a href="https://proceedings.neurips.cc/paper/2017/file/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf">LightGBM</a>. NeurIPS.</li>
<li>Hollmann et al. (2025). <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11711098/">Accurate predictions on small data with a tabular foundation model</a>. Nature.</li>
<li>Chen &amp; Guestrin (2016). <a href="https://arxiv.org/abs/1603.02754">XGBoost</a>. KDD.</li>
</ol>
<p class="small">Checked December 2026. GPT-4o has newer successors; it's used because its published figures are the most complete for a closed API model.</p>
</details>
</div>

<script>
(function(){
var root=document.querySelector('.pm');if(!root)return;
var $=function(id){return document.getElementById(id);};
var C={nlp:'#6d4bc4',cv:'#1f7a8c',tab:'#b06a12'};
// [name, domain, size, acc, speed, explain (1-5), detail]
var M=[
['DistilBERT','nlp',4,3,5,3,'66M params (≈265 MB). GLUE 77.0 vs BERT 79.5. CPU benchmark: 410 s vs 668 s for BERT. <b>Best for:</b> fast text classification on ordinary servers.'],
['BERT-base','nlp',3,4,3,3,'110M params (≈440 MB). GLUE 79.5, SQuAD F1 88.5. Understands text but doesn\'t generate it. <b>Best for:</b> accurate search and Q&amp;A.'],
['Llama 3.1 8B','nlp',2,3,3,3,'8B params: ≈16 GB at bf16, ≈5 GB at 4-bit. MMLU 69.4, HumanEval 72.6, 128k context. <b>Best for:</b> private, self-hosted chat and generation.'],
['GPT-4o (API)','nlp',1,5,3,1,'Size not disclosed. MMLU 88.7. ~1.4–1.9 s to first token; $2.50 / $10 per 1M tokens in/out. <b>Best for:</b> broad tasks with no infrastructure, after a privacy review.'],
['MobileNetV3-L','cv',5,3,5,3,'5.4M params (≈22 MB). 75.2% ImageNet top-1. 51 ms per image on a Pixel 1 phone. <b>Best for:</b> phones and embedded cameras.'],
['EfficientNet-B0','cv',5,4,4,3,'5.3M params (≈21 MB). 77.1% top-1 at 0.39 GFLOPs. <b>Best for:</b> balanced server-side image classification and transfer learning.'],
['EfficientNet-B7','cv',2,5,1,3,'66M params (≈265 MB). 84.3% top-1, but 37 GFLOPs (~95× B0). <b>Best for:</b> offline work where accuracy beats speed.'],
['XGBoost','tab',5,5,4,5,'Small tree ensemble. State of the art on medium tabular data in a 45-dataset study. Exact TreeSHAP explanations. <b>Best for:</b> decisions you must explain.'],
['LightGBM','tab',5,4,5,5,'Up to 20× faster training than standard boosting with almost the same accuracy. <b>Best for:</b> large datasets and everyday production.'],
['TabPFN v2','tab',3,5,3,3,'Pre-trained transformer for tables. Beat CatBoost tuned for 4 h, in 2.8 s, on datasets ≤10k rows. GPU recommended. <b>Best for:</b> small datasets, fast baselines.']];
function group(sel,cb){var bs=root.querySelectorAll(sel+' button');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});cb(b);});});}
// matrix
group('[aria-label="Filter by domain"]',function(b){var f=b.dataset.f;var k=0;root.querySelectorAll('#pm-table tbody tr').forEach(function(r){r.hidden=!(f==='all'||r.dataset.d===f);r.classList.remove('pop');if(!r.hidden){void r.offsetWidth;r.style.animationDelay=(k++*70)+'ms';r.classList.add('pop');}});});
var rows=root.querySelectorAll('#pm-table tbody tr');
function pick(r){rows.forEach(function(x){x.classList.toggle('sel',x===r);});var m=M[+r.dataset.i];$('pm-detail').innerHTML='<strong>'+m[0]+'</strong><br>'+m[6];}
rows.forEach(function(r){r.addEventListener('click',function(){pick(r);});r.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(r);}});});
// ranking
var rdom='all',w=[0,1,2,3].map(function(i){return $('w'+i);});
function rank(){var ws=w.map(function(x){return +x.value;}),tot=ws.reduce(function(a,b){return a+b;},0);
ws.forEach(function(v,i){$('o'+i).textContent=v;});
var list=M.filter(function(m){return rdom==='all'||m[1]===rdom;}).map(function(m){var s=tot?(m[2]*ws[0]+m[3]*ws[1]+m[4]*ws[2]+m[5]*ws[3])/tot:0;return [m[0],m[1],s];}).sort(function(a,b){return b[2]-a[2];});
var old={},ow={};$('pm-rank').querySelectorAll('.pm-row').forEach(function(r){old[r.dataset.k]=r.getBoundingClientRect().top;ow[r.dataset.k]=r.querySelector('.pm-bar span').style.width;});
$('pm-rank').innerHTML=tot?list.map(function(x,i){return '<div class="pm-row'+(i===0?' pm-win':'')+'" data-k="'+x[0]+'"><span>'+(i===0?'🏆 ':'')+x[0]+'</span><div class="pm-bar"><span data-w="'+(x[2]/5*100)+'%" style="width:'+(ow[x[0]]||'0%')+';background:'+C[x[1]]+'"></span></div><span>'+x[2].toFixed(1)+'</span></div>';}).join(''):'<p>Move at least one slider above 0.</p>';
var nr=$('pm-rank').querySelectorAll('.pm-row');nr.forEach(function(r){var o=old[r.dataset.k];if(o!==undefined){var d=o-r.getBoundingClientRect().top;if(d){r.style.transition='none';r.style.transform='translateY('+d+'px)';}}});
requestAnimationFrame(function(){requestAnimationFrame(function(){nr.forEach(function(r){r.style.transition='';r.style.transform='';var b=r.querySelector('.pm-bar span');b.style.width=b.dataset.w;});});});}
w.forEach(function(x){x.addEventListener('input',rank);});
group('#pm-rdom',function(b){rdom=b.dataset.v;rank();});
root.querySelectorAll('[data-p]').forEach(function(b){b.addEventListener('click',function(){b.dataset.p.split(',').forEach(function(v,i){w[i].value=v;});rank();});});
rank();
// game
var G=[
['🔔 A battery-powered smart doorbell must spot people on-device.',['EfficientNet-B7','MobileNetV3','GPT-4o'],1,'Tiny (5.4M params) and fast (51 ms on a phone). B7 would drain the battery.'],
['🏦 A bank must explain every loan decision to regulators.',['GPT-4o','XGBoost + SHAP','EfficientNet-B0'],1,'Trees give exact, per-decision SHAP explanations. A closed API can\'t show its reasoning.'],
['🏥 A hospital wants a chatbot over patient notes that can\'t leave its servers.',['GPT-4o API','Llama 3.1 8B','DistilBERT'],1,'Open weights run on the hospital\'s own GPU, so data stays in-house. DistilBERT can\'t chat.'],
['📨 Sort 50,000 support emails a day on CPU-only servers.',['Llama 3.1 8B','DistilBERT','GPT-4o'],1,'60% faster than BERT, runs on CPU, keeps 97% of its accuracy.'],
['🧪 You have only 800 rows of lab data and need a strong model today.',['EfficientNet-B7','TabPFN v2','BERT-base'],1,'Pre-trained for small tables. No tuning, results in seconds.']];
var gi=0,score=0;
function showQ(){var g=G[gi];$('pm-step').textContent='Scenario '+(gi+1)+' of '+G.length+' · Score: '+score;$('pm-q').textContent=g[0];$('pm-fb').textContent='';$('pm-next').hidden=true;$('pm-prog').style.width=(gi/G.length*100)+'%';
$('pm-opts').innerHTML=g[1].map(function(o,i){return '<button type="button" data-k="'+i+'">'+o+'</button>';}).join('');
$('pm-opts').querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){if($('pm-opts').dataset.done==='1')return;$('pm-opts').dataset.done='1';var ok=+b.dataset.k===g[2];if(ok)score++;b.className=ok?'right':'wrong';if(!ok)$('pm-opts').children[g[2]].className='right';if(ok)burst(b,40);else shake($('pm-gamebox'));$('pm-fb').innerHTML=(ok?'✅ <strong>Nice!</strong> ':'❌ <strong>Not quite.</strong> ')+g[3];$('pm-next').hidden=false;$('pm-next').textContent=gi<G.length-1?'Next ➜':'See my result';$('pm-step').textContent='Scenario '+(gi+1)+' of '+G.length+' · Score: '+score;});});
$('pm-opts').dataset.done='0';}
var done=false;
$('pm-next').addEventListener('click',function(){
if(done){done=false;gi=0;score=0;showQ();return;}
gi++;if(gi<G.length){showQ();return;}
done=true;$('pm-prog').style.width='100%';
var badge=score===5?'🏆 Model Selection Pro':score>=3?'🥈 Solid Selector':'🌱 Keep exploring the matrix';
$('pm-step').textContent='Done!';$('pm-q').textContent='You scored '+score+' of '+G.length+': '+badge;$('pm-opts').innerHTML='';$('pm-fb').textContent='';$('pm-next').textContent='↺ Play again';if(score>=3)burst($('pm-q'),score===5?120:70);});
showQ();
// tabs
var tabs=root.querySelectorAll('[data-t]');tabs.forEach(function(t){t.addEventListener('click',function(){tabs.forEach(function(x){x.setAttribute('aria-selected',x===t?'true':'false');});root.querySelectorAll('[data-panel]').forEach(function(p){p.hidden=p.dataset.panel!==t.dataset.t;});});});
// flip cards
root.querySelectorAll('.pm-flip').forEach(function(c){c.addEventListener('click',function(){c.classList.toggle('on');});});

// ---- motion ----
var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function burst(el,n){if(calm||!el.animate)return;var r=el.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2,cols=['#e19a28','#1f7a8c','#6d4bc4','#2f8f5b','#ffe08a','#c8553d'];
for(var i=0;i<n;i++){var c=document.createElement('div');c.className='pm-confetti';c.style.background=cols[i%cols.length];document.body.appendChild(c);
var a=Math.random()*Math.PI*2,v=80+Math.random()*180,dx=Math.cos(a)*v,dy=Math.sin(a)*v-120;
c.animate([{transform:'translate('+cx+'px,'+cy+'px) rotate(0)',opacity:1},{transform:'translate('+(cx+dx)+'px,'+(cy+dy+260)+'px) rotate('+(Math.random()*720)+'deg)',opacity:0}],{duration:1100+Math.random()*700,easing:'cubic-bezier(.2,.7,.4,1)'}).onfinish=(function(e){return function(){e.remove();};})(c);}}
function shake(el){el.classList.remove('pm-shake');void el.offsetWidth;el.classList.add('pm-shake');}
// floating dots
var dots=root.querySelector('.pm-dots');for(var d=0;d<18;d++){var i=document.createElement('i'),z=4+Math.random()*8;i.style.left=(Math.random()*100)+'%';i.style.width=i.style.height=z+'px';i.style.animationDuration=(6+Math.random()*8)+'s';i.style.animationDelay=(-Math.random()*10)+'s';dots.appendChild(i);}
// typing rotator
var words=['smaller?','more accurate?','faster?','explainable?','all of the above?'],wi=0,ci=words[0].length,del=true,ty=$('pm-type');
function tick(){var w=words[wi];if(calm){wi=(wi+1)%words.length;ty.textContent=words[wi];setTimeout(tick,2200);return;}
if(del){ci--;if(ci<=0){del=false;wi=(wi+1)%words.length;}}else{ci++;if(ci>=words[wi].length){del=true;ty.textContent=words[wi];setTimeout(tick,1600);return;}}
ty.textContent=words[wi].slice(0,ci)||' ';setTimeout(tick,del?45:85);}
setTimeout(tick,1600);
// scroll reveal + count-up
var kids=Array.prototype.filter.call(root.children,function(e){return !e.classList.contains('pm-hero')&&!e.classList.contains('pm-nav');});
function count(b){var n=+b.dataset.n,suf=b.dataset.s||'',t0=null;if(calm)return;function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1200),e=1-Math.pow(1-p,3);b.textContent=Math.round(n*e)+suf;if(p<1)requestAnimationFrame(f);}requestAnimationFrame(f);}
if('IntersectionObserver' in window&&!calm){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');en.target.querySelectorAll('[data-n]').forEach(count);io.unobserve(en.target);}});},{threshold:.12});
kids.forEach(function(k){k.classList.add('pm-reveal');io.observe(k);});}
// speed race
var R={cv:[['🏎️','MobileNetV3',1.2,'0.22 GFLOPs'],['🚗','EfficientNet-B0',1.6,'0.39 GFLOPs'],['🚚','EfficientNet-B7',4.8,'37 GFLOPs']],
nlp:[['🏎️','DistilBERT',2.5,'410 s'],['🚗','BERT-base',4.07,'668 s']]};
var NOTE={cv:'Lap times follow each model’s compute per image (log scale, so B7’s 95× gap still fits on screen). Sources: torchvision, EfficientNet and MobileNetV3 papers.',nlp:'Lap times are to scale: 410 s vs 668 s for one CPU pass over the same test set (DistilBERT paper).'};
var rk='cv',racing=false,rid=0;
function lanes(){$('pm-track').innerHTML=R[rk].map(function(c,i){return '<div class="pm-lane"><div class="pm-car" id="pm-car'+i+'"><span class="e">'+c[0]+'</span>'+c[1]+'<span class="pm-time"></span></div></div>';}).join('');$('pm-rnote').textContent=NOTE[rk];}
group('#pm-rsel',function(b){rid++;racing=false;$('pm-go').textContent='🚦 Start race';rk=b.dataset.v;lanes();});
$('pm-go').addEventListener('click',function(){if(racing)return;racing=true;lanes();var done=0,cars=R[rk],me=++rid;
requestAnimationFrame(function(){cars.forEach(function(c,i){var el=$('pm-car'+i),dist=el.parentNode.clientWidth-el.offsetWidth;el.classList.add('go');
el.style.transition=calm?'none':'transform '+c[2]+'s cubic-bezier(.3,.05,.5,1)';el.style.transform='translate('+dist+'px,-50%)';
setTimeout(function(){if(me!==rid)return;el.classList.remove('go');el.querySelector('.pm-time').textContent=(done===0?'🥇 ':'')+c[3];if(done===0)burst(el,25);done++;if(done===cars.length){racing=false;$('pm-go').textContent='🔁 Race again';}},calm?0:c[2]*1000);});});});
lanes();
})();
</script>
