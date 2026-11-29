---
layout: default
title: Inside a Neural Network
---

<style>
.nn {font-family:system-ui,sans-serif; color:#e2e8f0;background:#101827;padding:clamp(14px,3vw,32px);border-radius:16px;line-height:1.65}.nn h1,.nn h2,.nn h3{color:#f8fafc}.nn h2{border-bottom:1px solid #334155;padding-bottom:8px;margin-top:32px}.nn a{color:#7dd3fc}.nn-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}.nn-card{background:#1e293b;border:1px solid #334155;border-radius:12px;padding:18px}.nn-card h3{color:#7dd3fc;margin-top:0}.nn svg{width:100%;height:auto}.nn table{width:100%;color:#e2e8f0;display:table}.nn th,.nn td{background:#1e293b;border:1px solid #475569;padding:9px}.nn input{width:100%;accent-color:#38bdf8}.nn select{padding:8px;border-radius:6px}.nn small{color:#a5b4fc}.nn .metric{font-size:1.8rem;color:#67e8f9;font-weight:bold}.nn .hero{background:linear-gradient(120deg,#172554,#312e81);padding:24px;border-radius:12px}.nn .formula{font-family:monospace;color:#a5f3fc;overflow-wrap:anywhere}.nn .tag{color:#a5b4fc;font-size:.85rem;letter-spacing:1px}
  /* Fix interactive control readability */
.nn input[type="number"],
.nn input[type="text"],
.nn textarea,
.nn select {
  background-color: #0f172a !important;
  color: #f8fafc !important;
  border: 1px solid #64748b !important;
  border-radius: 8px;
  padding: 10px;
  font-size: 16px;
  box-sizing: border-box;
  color-scheme: dark;
}

.nn input::placeholder,
.nn textarea::placeholder {
  color: #94a3b8 !important;
  opacity: 1;
}

.nn textarea {
  width: 100%;
  min-height: 160px;
  font-family: monospace;
  line-height: 1.6;
}

.nn button {
  background-color: #0369a1 !important;
  color: #ffffff !important;
  border: 1px solid #38bdf8;
  border-radius: 8px;
  padding: 10px 18px;
  font-weight: 600;
  cursor: pointer;
}

.nn button:hover {
  background-color: #075985 !important;
}

.nn input:focus,
.nn textarea:focus,
.nn select:focus,
.nn button:focus-visible {
  outline: 2px solid #38bdf8;
  outline-offset: 2px;
}
</style>

<div class="nn" markdown="0">
<a href="../../">← Back to Portfolio</a>
<div class="hero"><div class="tag">AIML-501 · PORTFOLIO ARTIFACT 8</div><h1>Inside a Neural Network</h1><p>From data to prediction: a visual exploration of how artificial neural networks process information, learn patterns and improve through training.</p><small>Deep Learning · TensorFlow · Model Optimization · Data Visualization</small></div>
<h2>01 / Neural network architecture</h2>
<p>A neural network is a computational model made of interconnected units that transform input features into predictions. Hidden layers learn intermediate representations.</p>
<svg viewBox="0 0 640 300" role="img" aria-label="Fully connected neural network with two inputs, two hidden layers and one output">
<g stroke="#64748b" stroke-width="1.5" opacity=".65">
<line x1="65" y1="100" x2="235" y2="65"/>
<line x1="65" y1="100" x2="235" y2="140"/>
<line x1="65" y1="100" x2="235" y2="215"/>
<line x1="65" y1="180" x2="235" y2="65"/>
<line x1="65" y1="180" x2="235" y2="140"/>
<line x1="65" y1="180" x2="235" y2="215"/>
<line x1="235" y1="65" x2="405" y2="65"/>
<line x1="235" y1="65" x2="405" y2="140"/>
<line x1="235" y1="65" x2="405" y2="215"/>
<line x1="235" y1="140" x2="405" y2="65"/>
<line x1="235" y1="140" x2="405" y2="140"/>
<line x1="235" y1="140" x2="405" y2="215"/>
<line x1="235" y1="215" x2="405" y2="65"/>
<line x1="235" y1="215" x2="405" y2="140"/>
<line x1="235" y1="215" x2="405" y2="215"/>
<line x1="405" y1="65" x2="575" y2="140"/>
<line x1="405" y1="140" x2="575" y2="140"/>
<line x1="405" y1="215" x2="575" y2="140"/>
</g>
<circle cx="65" cy="100" r="19" fill="#38bdf8"/>
<circle cx="65" cy="180" r="19" fill="#38bdf8"/>
<text x="65" y="255" fill="#e2e8f0" text-anchor="middle" font-size="15">Input layer</text>
<circle cx="235" cy="65" r="19" fill="#a78bfa"/>
<circle cx="235" cy="140" r="19" fill="#a78bfa"/>
<circle cx="235" cy="215" r="19" fill="#a78bfa"/>
<text x="235" y="255" fill="#e2e8f0" text-anchor="middle" font-size="15">Hidden layer 1</text>
<circle cx="405" cy="65" r="19" fill="#a78bfa"/>
<circle cx="405" cy="140" r="19" fill="#a78bfa"/>
<circle cx="405" cy="215" r="19" fill="#a78bfa"/>
<text x="405" y="255" fill="#e2e8f0" text-anchor="middle" font-size="15">Hidden layer 2</text>
<circle cx="575" cy="140" r="19" fill="#34d399"/>
<text x="575" y="255" fill="#e2e8f0" text-anchor="middle" font-size="15">Output layer</text>
<path d="M65 280 H575 l-10 -6 M575 280 l-10 6" fill="none" stroke="#38bdf8"/><text x="320" y="275" text-anchor="middle" fill="#7dd3fc" font-size="13">Forward propagation</text></svg>
<p>Inputs supply features; hidden layers combine and transform them; the output layer produces a prediction. Connections carry trainable weights.</p>
<h2>02 / Six essential components</h2>
<div class="nn-grid">
<div class="nn-card"><h3>1. Layers</h3><p>Groups of neurons arranged in stages. Input layers receive features, hidden layers learn representations, and output layers generate predictions.</p><p class="formula">Input → Hidden → Output</p></div>
<div class="nn-card"><h3>2. Neurons</h3><p>A neuron combines weighted inputs and a bias, then applies an activation function to produce an output.</p><p class="formula">z = Σ(wᵢxᵢ) + b<br>a = f(z)</p></div>
<div class="nn-card"><h3>3. Weights</h3><p>Trainable coefficients that control the contribution of each input. Bias shifts the weighted sum. Training adjusts both to reduce error.</p><p class="formula">x₁ × w₁ + x₂ × w₂ + b</p></div>
<div class="nn-card"><h3>4. Activation functions</h3><p>Transform neuron inputs. Nonlinear activations allow networks to learn complex patterns beyond linear relationships.</p><p class="formula">ReLU · Sigmoid · Tanh</p></div>
<div class="nn-card"><h3>5. Loss functions</h3><p>Measure prediction error. Mean squared error is common in regression; cross-entropy is common in classification.</p><p class="formula">MSE = Σ(y − ŷ)² / n</p></div>
<div class="nn-card"><h3>6. Optimization algorithms</h3><p>Update parameters using gradients to minimize loss. Examples include SGD and Adam, which adapts updates using gradient statistics.</p><p class="formula">w ← w − η ∂L/∂w</p></div>
</div>
<h2>03 / Interactive neuron laboratory</h2>
<p>Adjust the inputs, weights and bias to see how a neuron responds. These are illustrative values, not trained model parameters.</p>
<div class="nn-grid"><div class="nn-card">
<label for="nx1">Input x₁: <span id="vx1">1</span></label><input id="nx1" type="range" min="-3" max="3" step="0.1" value="1"/>
<label for="nx2">Input x₂: <span id="vx2">2</span></label><input id="nx2" type="range" min="-3" max="3" step="0.1" value="2"/>
<label for="nw1">Weight w₁: <span id="vw1">0.5</span></label><input id="nw1" type="range" min="-3" max="3" step="0.1" value="0.5"/>
<label for="nw2">Weight w₂: <span id="vw2">-0.5</span></label><input id="nw2" type="range" min="-3" max="3" step="0.1" value="-0.5"/>
<label for="nb">Bias: <span id="vb">1</span></label><input id="nb" type="range" min="-3" max="3" step="0.1" value="1"/>
<label for="nf">Activation: </label><select id="nf"><option>ReLU</option><option>Sigmoid</option><option>Tanh</option></select></div>
<div class="nn-card"><h3>Weighted sum</h3><div class="metric" id="nz">0.500</div><h3>Neuron output</h3><div class="metric" id="na" aria-live="polite">0.500</div><p id="neq" class="formula">1 × 0.5 + 2 × -0.5 + 1 = 0.500</p><p>Changing a weight changes the influence of its input. The activation determines how the combined signal is transformed.</p></div></div>
<h2>04 / Activation functions compared</h2>
<div class="nn-grid">
<div class="nn-card"><h3>ReLU</h3><svg viewBox="0 0 240 145" role="img" aria-label="ReLU activation graph"><path d="M20 96.92307692307692 H220 M120 15 V125" stroke="#64748b" fill="none"/><polyline points="20.00,96.92 22.00,96.92 24.00,96.92 26.00,96.92 28.00,96.92 30.00,96.92 32.00,96.92 34.00,96.92 36.00,96.92 38.00,96.92 40.00,96.92 42.00,96.92 44.00,96.92 46.00,96.92 48.00,96.92 50.00,96.92 52.00,96.92 54.00,96.92 56.00,96.92 58.00,96.92 60.00,96.92 62.00,96.92 64.00,96.92 66.00,96.92 68.00,96.92 70.00,96.92 72.00,96.92 74.00,96.92 76.00,96.92 78.00,96.92 80.00,96.92 82.00,96.92 84.00,96.92 86.00,96.92 88.00,96.92 90.00,96.92 92.00,96.92 94.00,96.92 96.00,96.92 98.00,96.92 100.00,96.92 102.00,96.92 104.00,96.92 106.00,96.92 108.00,96.92 110.00,96.92 112.00,96.92 114.00,96.92 116.00,96.92 118.00,96.92 120.00,96.92 122.00,95.38 124.00,93.85 126.00,92.31 128.00,90.77 130.00,89.23 132.00,87.69 134.00,86.15 136.00,84.62 138.00,83.08 140.00,81.54 142.00,80.00 144.00,78.46 146.00,76.92 148.00,75.38 150.00,73.85 152.00,72.31 154.00,70.77 156.00,69.23 158.00,67.69 160.00,66.15 162.00,64.62 164.00,63.08 166.00,61.54 168.00,60.00 170.00,58.46 172.00,56.92 174.00,55.38 176.00,53.85 178.00,52.31 180.00,50.77 182.00,49.23 184.00,47.69 186.00,46.15 188.00,44.62 190.00,43.08 192.00,41.54 194.00,40.00 196.00,38.46 198.00,36.92 200.00,35.38 202.00,33.85 204.00,32.31 206.00,30.77 208.00,29.23 210.00,27.69 212.00,26.15 214.00,24.62 216.00,23.08 218.00,21.54 220.00,20.00" fill="none" stroke="#38bdf8" stroke-width="3"/><g fill="#cbd5e1" font-size="10"><text x="20" y="140">−4</text><text x="118" y="140">0</text><text x="210" y="140">4</text><text x="125" y="13">f(z)</text></g></svg><p class="formula">max(0,z)</p><p>Zero for negative inputs; linear for positive inputs. Common in hidden layers.</p></div>
<div class="nn-card"><h3>Sigmoid</h3><svg viewBox="0 0 240 145" role="img" aria-label="Sigmoid activation graph"><path d="M20 70.0 H220 M120 15 V125" stroke="#64748b" fill="none"/><polyline points="20.00,69.25 22.00,69.19 24.00,69.12 26.00,69.05 28.00,68.97 30.00,68.89 32.00,68.80 34.00,68.71 36.00,68.60 38.00,68.49 40.00,68.37 42.00,68.24 44.00,68.10 46.00,67.95 48.00,67.79 50.00,67.61 52.00,67.42 54.00,67.22 56.00,67.01 58.00,66.78 60.00,66.53 62.00,66.27 64.00,65.99 66.00,65.69 68.00,65.37 70.00,65.03 72.00,64.67 74.00,64.29 76.00,63.88 78.00,63.45 80.00,63.00 82.00,62.52 84.00,62.02 86.00,61.49 88.00,60.94 90.00,60.36 92.00,59.75 94.00,59.12 96.00,58.46 98.00,57.78 100.00,57.08 102.00,56.36 104.00,55.61 106.00,54.85 108.00,54.07 110.00,53.28 112.00,52.47 114.00,51.65 116.00,50.83 118.00,50.00 120.00,49.17 122.00,48.33 124.00,47.50 126.00,46.68 128.00,45.86 130.00,45.05 132.00,44.26 134.00,43.48 136.00,42.72 138.00,41.97 140.00,41.25 142.00,40.55 144.00,39.87 146.00,39.21 148.00,38.58 150.00,37.98 152.00,37.40 154.00,36.84 156.00,36.31 158.00,35.81 160.00,35.33 162.00,34.88 164.00,34.45 166.00,34.04 168.00,33.66 170.00,33.30 172.00,32.96 174.00,32.64 176.00,32.34 178.00,32.06 180.00,31.80 182.00,31.55 184.00,31.32 186.00,31.11 188.00,30.91 190.00,30.72 192.00,30.55 194.00,30.39 196.00,30.24 198.00,30.10 200.00,29.97 202.00,29.84 204.00,29.73 206.00,29.63 208.00,29.53 210.00,29.44 212.00,29.36 214.00,29.28 216.00,29.21 218.00,29.14 220.00,29.08" fill="none" stroke="#38bdf8" stroke-width="3"/><g fill="#cbd5e1" font-size="10"><text x="20" y="140">−4</text><text x="118" y="140">0</text><text x="210" y="140">4</text><text x="125" y="13">f(z)</text></g></svg><p class="formula">1 / (1 + exp(−z))</p><p>Maps values to (0,1); useful for binary classification outputs.</p></div>
<div class="nn-card"><h3>Tanh</h3><svg viewBox="0 0 240 145" role="img" aria-label="Tanh activation graph"><path d="M20 70.0 H220 M120 15 V125" stroke="#64748b" fill="none"/><polyline points="20.00,111.64 22.00,111.63 24.00,111.63 26.00,111.62 28.00,111.61 30.00,111.60 32.00,111.59 34.00,111.58 36.00,111.57 38.00,111.55 40.00,111.53 42.00,111.50 44.00,111.48 46.00,111.44 48.00,111.40 50.00,111.36 52.00,111.31 54.00,111.24 56.00,111.17 58.00,111.09 60.00,110.99 62.00,110.87 64.00,110.73 66.00,110.57 68.00,110.39 70.00,110.17 72.00,109.91 74.00,109.62 76.00,109.27 78.00,108.87 80.00,108.40 82.00,107.86 84.00,107.24 86.00,106.52 88.00,105.69 90.00,104.74 92.00,103.65 94.00,102.41 96.00,101.01 98.00,99.43 100.00,97.67 102.00,95.70 104.00,93.54 106.00,91.17 108.00,88.59 110.00,85.83 112.00,82.90 114.00,79.81 116.00,76.61 118.00,73.33 120.00,70.00 122.00,66.67 124.00,63.39 126.00,60.19 128.00,57.10 130.00,54.17 132.00,51.41 134.00,48.83 136.00,46.46 138.00,44.30 140.00,42.33 142.00,40.57 144.00,38.99 146.00,37.59 148.00,36.35 150.00,35.26 152.00,34.31 154.00,33.48 156.00,32.76 158.00,32.14 160.00,31.60 162.00,31.13 164.00,30.73 166.00,30.38 168.00,30.09 170.00,29.83 172.00,29.61 174.00,29.43 176.00,29.27 178.00,29.13 180.00,29.01 182.00,28.91 184.00,28.83 186.00,28.76 188.00,28.69 190.00,28.64 192.00,28.60 194.00,28.56 196.00,28.52 198.00,28.50 200.00,28.47 202.00,28.45 204.00,28.43 206.00,28.42 208.00,28.41 210.00,28.40 212.00,28.39 214.00,28.38 216.00,28.37 218.00,28.37 220.00,28.36" fill="none" stroke="#38bdf8" stroke-width="3"/><g fill="#cbd5e1" font-size="10"><text x="20" y="140">−4</text><text x="118" y="140">0</text><text x="210" y="140">4</text><text x="125" y="13">f(z)</text></g></svg><p class="formula">tanh(z)</p><p>Maps values to (−1,1), providing zero-centered activations.</p></div>
</div>
<h2>05 / How a neural network learns</h2>
<div class="nn-grid"><div class="nn-card"><h3>Forward pass</h3><p>Compute predictions using current weights.</p></div><div class="nn-card"><h3>Calculate loss</h3><p>Compare predictions with target values.</p></div><div class="nn-card"><h3>Backpropagation</h3><p>Use the chain rule to calculate gradients of loss with respect to parameters.</p></div><div class="nn-card"><h3>Update and repeat</h3><p>The optimizer adjusts weights and biases. Repeat across training batches and epochs.</p></div></div>
<p class="formula">Prediction → Loss → Gradients → Parameter update ↻</p>
<div class="nn-card"><h3>Loss example</h3><p>For target 1 and prediction 0.7, squared error = (1 − 0.7)² = 0.09. A prediction of 0.9 reduces it to 0.01. Lower training loss does not necessarily imply better performance on unseen data.</p></div>
<h2>06 / TensorFlow Playground experiments</h2>
<p><a href="https://playground.tensorflow.org/" target="_blank" rel="noopener">Open TensorFlow Neural Network Playground ↗</a></p>
<p>Use classification mode. Keep the learning rate, activation, train/test split and batch size fixed when comparing one variable at a time. Record actual training and test losses at a common epoch count, and note elapsed time. The following are hypotheses to test, not measured results.</p>
<table><thead><tr><th>Experiment</th><th>Configuration</th><th>Expected insight</th></tr></thead><tbody><tr><td>Baseline</td><td>Circle; x₁,x₂; 2 hidden layers of 4 neurons; noise 0</td><td>Nonlinear boundary</td></tr><tr><td>Data type</td><td>Spiral; otherwise baseline</td><td>More complex boundary</td></tr><tr><td>Noise</td><td>Circle; noise 30</td><td>Potentially higher test loss</td></tr><tr><td>Features</td><td>Circle; add x₁²,x₂²</td><td>May simplify learning</td></tr><tr><td>Depth</td><td>Circle; 3 hidden layers of 4 neurons</td><td>Greater capacity, not guaranteed improvement</td></tr></tbody></table>
<div class="nn-card"><h3>Experiment results worksheet</h3><p>Enter your actual measurements below after running the experiments. Entries are temporary; copy them into the page source to publish your results.</p><div style="overflow-x:auto"><table><thead><tr><th>Experiment</th><th>Epoch</th><th>Train loss</th><th>Test loss</th><th>Seconds</th></tr></thead><tbody id="nn-results"></tbody></table></div><button id="nn-copy" type="button">Copy results as Markdown</button><textarea id="nn-export" aria-label="Markdown results" rows="5" style="width:100%;margin-top:12px" readonly></textarea></div>
<h2>07 / Professional applications</h2>
<div class="nn-grid"><div class="nn-card"><h3>Computer vision</h3><p>Recognize objects and classify images.</p></div><div class="nn-card"><h3>Natural language processing</h3><p>Learn language representations for classification and generation.</p></div><div class="nn-card"><h3>Software validation</h3><p>Potentially identify anomalous CI pipeline behavior using historical test and performance data.</p></div></div>
<h2>08 / Summary and learning reflection</h2>
<p>Visualizing neural networks makes the relationships between architecture, parameter updates and predictions easier to understand. The interactive neuron illustrates how weights, biases and activation functions influence outputs, while the training cycle connects loss and optimization. This artifact demonstrates how complex AI concepts can be communicated through diagrams, equations and interactive examples. The proposed experiments provide a framework for investigating generalization, data complexity and feature selection.</p>
<h2>References</h2>
<p>Goodfellow, I., Bengio, Y., &amp; Courville, A. (2016). <em>Deep learning.</em> MIT Press. <a href="https://www.deeplearningbook.org/">https://www.deeplearningbook.org/</a></p>
<p>Google. (n.d.). <em>TensorFlow Playground.</em> <a href="https://playground.tensorflow.org/">https://playground.tensorflow.org/</a></p>
<p>Google. (n.d.). <em>Machine learning crash course: Neural networks.</em> <a href="https://developers.google.com/machine-learning/crash-course/neural-networks">Google for Developers</a></p>
<a href="../../">← Back to Portfolio</a>
</div>
<script>
(function(){
const keys=['x1','x2','w1','w2','b'];const el=id=>document.getElementById(id);
function update(){const v=keys.map(k=>{const n=Number(el('n'+k).value);el('v'+k).textContent=n;return n;});const [x,y,w,u,b]=v;const z=x*w+y*u+b;const f=el('nf').value;const a=f==='ReLU'?Math.max(0,z):f==='Sigmoid'?1/(1+Math.exp(-z)):Math.tanh(z);el('nz').textContent=z.toFixed(3);el('na').textContent=a.toFixed(3);el('neq').textContent=`${x} × ${w} + ${y} × ${u} + ${b} = ${z.toFixed(3)}`;}
keys.forEach(k=>el('n'+k).addEventListener('input',update));el('nf').addEventListener('change',update);update();
const names=['Baseline','Data type','Noise','Features','Depth'];names.forEach(name=>{const tr=document.createElement('tr');const td=document.createElement('td');td.textContent=name;tr.appendChild(td);['Epoch','Train loss','Test loss','Seconds'].forEach(label=>{const cell=document.createElement('td');const input=document.createElement('input');input.type='number';input.min='0';input.step='any';input.style.minWidth='65px';input.setAttribute('aria-label',name+' '+label);cell.appendChild(input);tr.appendChild(cell);});el('nn-results').appendChild(tr);});
el('nn-copy').addEventListener('click',()=>{const rows=[...el('nn-results').rows].map((r,i)=>'| '+[names[i],...[...r.querySelectorAll('input')].map(n=>n.value||'Not recorded')].join(' | ')+' |');const result=['| Experiment | Epoch | Train loss | Test loss | Seconds |','|---|---|---|---|---|',...rows].join('\n');el('nn-export').value=result;el('nn-export').select();if(navigator.clipboard)navigator.clipboard.writeText(result).catch(()=>{});});
})();
</script>
