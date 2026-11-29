---
title: Explainable AI
---
<style>
.xai {color:#172b40;background:#f5f8fc;padding:24px;border-radius:16px;font:16px/1.6 system-ui,sans-serif}.xai h1,.xai h2,.xai h3{color:#173b62}.xai-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px}.xai-card{background:white;border:1px solid #d5e0ed;border-radius:12px;padding:18px}.xai-hero{background:#173b62;color:white;padding:24px;border-radius:12px}.xai-hero h1{color:white}.xai-flow{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center}.xai-step{background:#e0edfa;padding:15px;border-radius:8px;flex:1;min-width:120px;text-align:center}.xai table{width:100%;background:white;color:#172b40}.xai th,.xai td{padding:9px;border:1px solid #d5e0ed}.xai th{background:#e0edfa;color:#172b40}.xai a{color:#14569b}.xai-bar{height:12px;background:#dbe5ef;border-radius:8px;overflow:hidden}.xai-bar span{display:block;height:100%;background:#287b78}.xai small{color:#43566b}

.xai{padding:clamp(12px,3vw,28px)}.xai h2{margin-top:34px}.xai-card{transition:transform .2s,box-shadow .2s}.xai-card:hover{transform:translateY(-3px);box-shadow:0 8px 22px #173b6218}.xai button{background:#173b62;color:#fff;border:0;border-radius:8px;padding:10px 15px;cursor:pointer;font:inherit}.xai button:focus-visible,.xai input:focus-visible,.xai summary:focus-visible{outline:3px solid #e19a28;outline-offset:3px}.xai-nav{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.xai-nav a{background:#e0edfa;padding:7px 12px;border-radius:20px;text-decoration:none}.xai details{background:white;border:1px solid #d5e0ed;border-radius:10px;padding:12px;margin:8px 0}.xai summary{cursor:pointer;font-weight:700;color:#173b62}.xai-step{position:relative;animation:xaiPulse 6s infinite}.xai-step:nth-of-type(2){animation-delay:1s}.xai-step:nth-of-type(3){animation-delay:2s}.xai-step:nth-of-type(4){animation-delay:3s}@keyframes xaiPulse{0%,18%,100%{box-shadow:none}8%{box-shadow:0 0 0 4px #287b7860}}.xai-bar span{transition:width .45s ease}.xai-lab{background:#fff;border:1px solid #d5e0ed;padding:18px;border-radius:14px}.xai-lab input{width:100%;accent-color:#287b78}.xai-matrix{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0}.xai-cell{padding:12px;text-align:center;border-radius:8px;background:#d8eee3;color:#173b40}.xai-cell.bad{background:#f8dfd8;color:#742c24}.xai-cell strong{display:block;font-size:26px}.xai-hero p{color:#e6effa}.xai a:hover{text-decoration:underline}@media(prefers-reduced-motion:reduce){.xai *, .xai *:before{animation:none!important;transition:none!important}}@media(max-width:500px){.xai-flow>span{display:none}.xai-step{min-width:100%}.xai table{display:block;overflow-x:auto}}
</style>
<div class="xai" markdown="1">

[← Back to Portfolio](../../)

<div class="xai-hero">
<h1>Explainable AI: From Black Box to Trustworthy AI</h1>
<p>AIML-501 · Portfolio Artifact 10</p>
<p>Understand the output. Validate the evidence. Build justified trust.</p>
</div>

<nav class="xai-nav" aria-label="Artifact sections"><a href="#xai-start">Understand</a><a href="#xai-challenges">Challenges</a><a href="#xai-industry">Industry</a><a href="#xai-validation">Validate</a><a href="#xai-metrics">Try the simulator</a></nav>

<h2 id="xai-start">01 · What is explainable AI?</h2>

Explainable AI (XAI) helps people understand why an AI system produces a result, what evidence supports it, and where its limitations lie.

<div class="xai-flow"><div class="xai-step">Input<br>Question or data</div><span>→</span><div class="xai-step">AI model<br>Complex computation</div><span>→</span><div class="xai-step">Output<br>Prediction or answer</div><span>→</span><div class="xai-step">Verification<br>Evidence and review</div></div>

<div class="xai-grid">
<div class="xai-card"><h3>Healthcare</h3>Understand evidence behind a clinical recommendation.</div>
<div class="xai-card"><h3>Finance</h3>Identify relevant factors in a lending decision.</div>
<div class="xai-card"><h3>Law</h3>Verify citations and challenge unsupported claims.</div>
</div>

<div class="xai-lab">
<h3>Try it: Would you trust this AI alert?</h3>
<p><strong>Prediction:</strong> A software component may contain a defect.</p>
<details><summary>1 · Reveal the explanation</summary><p>The illustrative model highlights repeated test failures and unusual execution time. These are possible indicators, not proof of a defect.</p></details>
<details><summary>2 · Check the evidence</summary><p>Inspect the test logs and reproduce the failure. Change one input at a time to see whether the prediction responds as expected.</p></details>
<details><summary>3 · Make a responsible decision</summary><p>Ask an engineer to verify the defect before blocking a release. A plausible explanation is not necessarily a faithful account of internal computation.</p></details>
</div>

<h2 id="xai-challenges">02 · Why are language models difficult to explain?</h2>

<div class="xai-grid">
<div class="xai-card"><h3>Complexity</h3>Billions of interacting parameters distribute information across layers.</div>
<div class="xai-card"><h3>Opacity</h3>No single neuron or attention map necessarily explains an answer.</div>
<div class="xai-card"><h3>Unfaithful explanations</h3>A convincing explanation may not reflect the actual computation.</div>
<div class="xai-card"><h3>Data bias</h3>Training patterns can reproduce stereotypes and uneven performance.</div>
<div class="xai-card"><h3>Regulatory challenges</h3>Privacy, documentation and accountability obligations vary by jurisdiction and use case.</div>
<div class="xai-card"><h3>Variability</h3>Small changes in wording can alter an answer or its explanation.</div>
</div>

<h2 id="xai-industry">03 · How industry researchers improve transparency</h2>

<div class="xai-grid">
<div class="xai-card"><h3>OpenAI · GPT</h3>Research on sparse autoencoders identifies interpretable features in model activations. <a href="https://openai.com/index/extracting-concepts-from-gpt-4/">Research: Extracting concepts from GPT-4</a></div>
<div class="xai-card"><h3>Anthropic · Claude</h3>Feature analysis and circuit tracing investigate how internal representations contribute to outputs. <a href="https://www.anthropic.com/research/mapping-mind-language-model">Research: Mapping the mind of a language model</a></div>
<div class="xai-card"><h3>Google · Gemini</h3>Gemini technical reports document benchmark evaluations, capabilities and limitations. <a href="https://arxiv.org/abs/2312.11805">Research: Gemini technical report</a></div>
<div class="xai-card"><h3>Meta · Llama</h3>Published model weights, technical reports and evaluations enable independent investigation of model behavior. <a href="https://arxiv.org/abs/2407.21783">Research: The Llama 3 herd of models</a></div>
</div>

| Technique | What it reveals | Limitation |
|---|---|---|
| Attention visualization | Relationships between tokens | Not proof of causal influence |
| Probing | Information encoded in representations | Does not prove the model uses it |
| Feature analysis | Patterns in internal activations | Features may be incomplete |
| Attribution and ablation | Effects of changing inputs or activations | Results depend on intervention design |
| User-facing rationale | Evidence and a concise justification | Not a guaranteed trace of internal reasoning |

<h2 id="xai-validation">04 · Validate before trusting</h2>

<div class="xai-flow"><div class="xai-step">Independent test data</div><span>→</span><div class="xai-step">Benchmark and stress test</div><span>→</span><div class="xai-step">Measure and review</div><span>→</span><div class="xai-step">Monitor and improve</div></div>

| Validation method | Purpose |
|---|---|
| Holdout evaluation | Measure generalization on unseen examples |
| Cross-validation | Estimate stability across data splits when fitting smaller models or evaluators |
| Red teaming | Identify safety failures and unusual inputs |
| Counterfactual testing | Check sensitivity to irrelevant demographic changes |
| Human review | Assess factuality, usefulness and explanation quality |

<h2 id="xai-metrics">05 · Interactive performance lab</h2>

<div class="xai-lab" id="xai-lab">
<p>Explore a hypothetical test set of 100 components: 50 defective and 50 healthy. Move the sliders to see how errors change model performance.</p>
<label for="xai-fn">Missed defects (false negatives): <output id="xai-fnv">5</output></label>
<input id="xai-fn" type="range" min="0" max="50" value="5">
<label for="xai-fp">False alarms (false positives): <output id="xai-fpv">5</output></label>
<input id="xai-fp" type="range" min="0" max="50" value="5">
<div class="xai-matrix" aria-label="Confusion matrix"><div class="xai-cell"><strong id="xai-tp">45</strong>Detected defects (TP)</div><div class="xai-cell bad"><strong id="xai-fnc">5</strong>Missed defects (FN)</div><div class="xai-cell bad"><strong id="xai-fpc">5</strong>False alarms (FP)</div><div class="xai-cell"><strong id="xai-tn">45</strong>Correct healthy (TN)</div></div>
<div class="xai-grid" aria-live="polite">
<div class="xai-card"><h3>Accuracy: <span id="xai-acc">90%</span></h3><div class="xai-bar"><span id="xai-acc-bar" style="width:90%"></span></div><p>All correct predictions</p></div>
<div class="xai-card"><h3>Precision: <span id="xai-pre">90%</span></h3><div class="xai-bar"><span id="xai-pre-bar" style="width:90%"></span></div><p>How trustworthy are defect alerts?</p></div>
<div class="xai-card"><h3>Recall: <span id="xai-rec">90%</span></h3><div class="xai-bar"><span id="xai-rec-bar" style="width:90%"></span></div><p>How many real defects are detected?</p></div>
<div class="xai-card"><h3>F1 score: <span id="xai-f1">90%</span></h3><div class="xai-bar"><span id="xai-f1-bar" style="width:90%"></span></div><p>Balance of precision and recall</p></div>
</div>
<p id="xai-insight" aria-live="polite">Five defects are missed and five false alarms require investigation.</p>
<button type="button" id="xai-reset">Reset example</button>
<p><small>Simulation only; not measured GPT performance. Undefined precision or F1 is displayed as N/A.</small></p>
<noscript>Enable JavaScript to adjust the simulation. The initial example remains visible.</noscript>
</div>
<script>
(function(){const get=id=>document.getElementById('xai-'+id);const fn=get('fn'),fp=get('fp');if(!fn||!fp)return;function update(){const n=+fn.value,p=+fp.value,t=50-n,h=50-p;for(const [k,v] of Object.entries({fnv:n,fpv:p,fnc:n,fpc:p,tp:t,tn:h}))get(k).textContent=v;const values={acc:(t+h)/100,pre:t+p?t/(t+p):null,rec:t/50,f1:2*t+n+p?2*t/(2*t+n+p):null};for(const [k,v] of Object.entries(values)){get(k).textContent=v===null?'N/A':(v*100).toFixed(1)+'%';get(k+'-bar').style.width=(v===null?0:v*100)+'%';}get('insight').textContent=n+' real defects missed; '+p+' healthy components flagged. '+(n>p?'Prioritize recall to reduce missed defects.':p>n?'Investigate precision to reduce false alarms.':'Review both error types before deployment.');}fn.addEventListener('input',update);fp.addEventListener('input',update);get('reset').addEventListener('click',()=>{fn.value=5;fp.value=5;update();});update();})();
</script>

For generative AI, also measure factual accuracy, citation correctness, harmful-output rate, subgroup performance gaps and explanation faithfulness. Test faithfulness by checking whether changes to cited evidence affect outputs as expected. High accuracy alone does not establish explainability or fairness.

## 06 · Personal reflection

This artifact helped me understand that an accurate AI prediction is not necessarily an understandable or trustworthy one. In software validation, I can apply these concepts by examining the evidence behind automated defect alerts, measuring missed defects and false alarms, and ensuring engineers can review important decisions. Explainability and rigorous validation work together to support responsible automation.

## References

- OpenAI. (2024). [Extracting concepts from GPT-4](https://openai.com/index/extracting-concepts-from-gpt-4/).
- Anthropic. (2024). [Mapping the mind of a large language model](https://www.anthropic.com/research/mapping-mind-language-model).
- Gemini Team. (2023). [Gemini: A family of highly capable multimodal models](https://arxiv.org/abs/2312.11805).
- Dubey et al. (2024). [The Llama 3 herd of models](https://arxiv.org/abs/2407.21783).
- National Institute of Standards and Technology. (2023). [AI Risk Management Framework](https://doi.org/10.6028/NIST.AI.100-1).

</div>
