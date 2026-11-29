---
title: AI Infrastructure for Fraud Detection
---
<style>
.a9{font-family:system-ui,sans-serif;line-height:1.55;color:#172b40;background:#f4f7fb;padding:clamp(12px,3vw,28px);border-radius:18px}.a9 *{box-sizing:border-box}.a9 h1,.a9 h2,.a9 h3{color:#17365b;margin:0 0 10px}.a9 h2{margin-top:28px;font-size:1.35rem}.a9 p{margin:6px 0 12px}.a9 .hero{background:#17365b;color:#fff;padding:26px;border-radius:14px}.a9 .hero h1{color:#fff;font-size:clamp(24px,4vw,36px)}.a9 .hero p{color:#e1ebf7}.a9 .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:12px}.a9 .tile{background:white;border:1px solid #d5dfeb;border-radius:12px;padding:16px;color:#172b40}.a9 .num{font-size:30px;font-weight:750;color:#175d87}.a9 .small{font-size:13px;color:#42566b}.a9 .flow{max-width:580px;margin:auto;text-align:center}.a9 .step{background:white;border:1px solid #cbd8e8;border-left:5px solid #26799a;border-radius:10px;padding:12px}.a9 .arrow{color:#26799a;font-size:22px;font-weight:bold}.a9 .bar{height:10px;background:#e3eaf2;border-radius:8px;overflow:hidden;margin:6px 0 12px}.a9 .bar span{display:block;height:100%;background:#26799a}.a9 .warn{border-left:5px solid #b56a16;background:#fff7e8;padding:14px;border-radius:8px;color:#56380e}.a9 table{width:100%;border-collapse:collapse;background:white;color:#172b40;font-size:14px}.a9 th,.a9 td{padding:9px;border:1px solid #d5dfeb;text-align:left}.a9 th{background:#e5edf7;color:#17365b}.a9 a{color:#155e91}.a9 .scroll{overflow-x:auto}.a9 .hero a{color:#dbeafe}
</style>
<div class="a9" markdown="0">
<div class="hero">
<p>AIML-501 · Workshop 3 · Portfolio Artifact 9</p>
<h1>🛡️ AI Infrastructure for Fraud Detection</h1>
<p>Scenario D · A secure, human-reviewed approach to suspicious transactions.</p>
<a href="../../">← Back to Portfolio</a>
</div>
<h2>01 · The goal</h2>
<div class="grid">
<div class="tile"><h3>🎯 Task</h3>Score transactions and prioritize suspicious activity.</div>
<div class="tile"><h3>👥 Users</h3>Fraud analysts and financial risk teams.</div>
<div class="tile"><h3>⚙️ Approach</h3>Rules + supervised ML on structured transaction data. No LLM required.</div>
</div>
<h2>02 · Architecture</h2>
<div class="flow">
<div class="step"><strong>Approved transaction records</strong><br><span class="small">Data engineering · authorized history and mature fraud labels</span></div><div class="arrow">↓</div>
<div class="step"><strong>Prepare and validate data</strong><br><span class="small">Data engineering · clean, minimize and protect inputs</span></div><div class="arrow">↓</div>
<div class="grid"><div class="step"><strong>Rules engine</strong><br>Known risk patterns</div><div class="step"><strong>ML classifier</strong><br>Logistic regression / decision trees</div></div><div class="small">ML engineering · train and maintain both components</div><div class="arrow">↓</div>
<div class="step"><strong>Risk score → prioritized review queue</strong><br><span class="small">Application team · secure internal API</span></div><div class="arrow">↓</div>
<div class="step"><strong>Human investigation and decision</strong><br><span class="small">Fraud analysts · review evidence before action</span></div><div class="arrow">↓</div>
<div class="step"><strong>Monitoring and feedback ↺</strong><br><span class="small">ML operations / risk team · confirmed labels, drift, errors and controlled updates</span></div>
</div>
<h2>03 · Infrastructure and ownership</h2>
<div class="grid">
<div class="tile"><h3>🖥 Hosting & compute</h3>Approved private cloud or internal servers; CPU-based training and scoring. IT owns uptime, capacity and latency.</div>
<div class="tile"><h3>🔒 Security & access</h3>Security team manages role-based access, MFA, encryption and vulnerability reviews. No unapproved external APIs.</div>
<div class="tile"><h3>🗄 Data & logging</h3>Data owner approves retention and deletion. Log scores, model versions, errors and analyst actions without unnecessary sensitive fields.</div>
<div class="tile"><h3>🔄 Updates</h3>ML team reviews drift monthly and retrains when justified by mature labels. Validate and approve each version before release.</div>
</div>
<h2>04 · Training and release</h2>
<div class="tile"><strong>Chronological data split (proposed)</strong><div style="display:flex;height:34px;margin:12px 0;color:white;font-weight:bold;text-align:center"><div style="width:70%;background:#205b86;padding:5px">70%</div><div style="width:15%;background:#08776f;padding:5px">15%</div><div style="width:15%;background:#8a5417;padding:5px">15%</div></div><div class="small">Training · Validation · Held-out testing, respectively</div><p>Train → tune threshold → test → approve → shadow pilot → monitor. Keep future information out of training features.</p></div>
<h2>05 · Why not a simpler or external solution?</h2>
<div class="scroll"><table><tr><th>Approach</th><th>Benefit</th><th>Tradeoff</th></tr><tr><td>Rules only</td><td>Easy to explain and deploy</td><td>Manual updates; limited adaptability</td></tr><tr><td><strong>Hybrid (selected)</strong></td><td>Known rules plus learned patterns</td><td>More testing and model maintenance</td></tr><tr><td>External AI API</td><td>Less internal hosting</td><td>Vendor fees, latency and privacy review</td></tr></table></div>
<h2>06 · Estimated pilot costs</h2>
<div class="grid"><div class="tile"><span class="small">Illustrative monthly total</span><div class="num">$875</div><span class="small">Not a vendor quote</span></div><div class="tile"><strong>Compute $150 · Storage $50</strong><div class="bar"><span style="width:23%"></span></div><strong>Monitoring $75 · Security $100</strong><div class="bar"><span style="width:20%"></span></div><strong>Maintenance $500</strong><div class="bar"><span style="width:57%"></span></div><span class="small">10 hours × $50/hour</span></div></div>
<p class="small">Classroom assumptions only. Transaction volume, integration, analyst staffing, licensing and retraining can increase actual costs.</p>
<h2>07 · Is it ready?</h2>
<div class="grid"><div class="tile"><div class="num">99%</div>Accuracy<div class="bar"><span style="width:99%"></span></div><span class="small">Never-flag baseline ≈ 99%</span></div><div class="tile"><div class="num">60%</div>Recall<div class="bar"><span style="width:60%"></span></div><span class="small">40% of fraud missed</span></div><div class="tile"><div class="num">15%</div>Precision<div class="bar"><span style="width:15%"></span></div><span class="small">85% of alerts are false alarms</span></div></div>
<p class="small">Instructor-provided fictional results. Fraud prevalence is below 1%; labels arrive weeks late.</p>
<div class="warn"><strong>Decision: delay production deployment.</strong> Test thresholds against analyst capacity, check subgroup errors and measure near-real-time latency before a controlled pilot.</div>
<h2>08 · Approval and safety boundaries</h2>
<div class="tile"><strong>Before using protected records:</strong> privacy, legal and security teams must approve data access and applicable payment-data requirements. Verify vendor security documentation, contracts, retention, subprocessors and incident-response terms if a vendor is used. No approvals are confirmed in this scenario.</div>
<div class="grid" style="margin-top:12px"><div class="tile"><h3>✓ May</h3>Score and prioritize transactions for review.</div><div class="tile"><h3>✕ Must not</h3>Automatically block purchases, suspend accounts or accuse customers of fraud.</div><div class="tile"><h3>⚠ Pause / rollback</h3>Stop for security failures, excessive alerts, unfair errors or latency breaches. IT and risk teams restore the approved rules-based process; retire if failures persist.</div></div>
<h2>09 · Personal reflection</h2>
<div class="tile">I learned that building an AI system is not just about model accuracy. Infrastructure, cost, privacy and human review are also important. This scenario helped me understand why a simpler model and careful testing may be more useful than a complex AI solution.</div>
<p class="small">Source: AIML-501 Workshop 3 Residency, Scenario D, Challenges 1–4. Architecture, costs and training split are proposed designs, not actual implementation results.</p>
</div>
