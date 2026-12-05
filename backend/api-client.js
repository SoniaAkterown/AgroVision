const API_BASE = window.location.origin;

async function agroPost(endpoint, payload) {
  const res = await fetch(`${API_BASE}${endpoint}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  return res.json();
}

async function agroGet(endpoint) {
  const res = await fetch(`${API_BASE}${endpoint}`);
  return res.json();
}

// 1. Soil Analysis API Hook (soil.html)
window.syncSoilToBackend = async function () {
  const payload = {
    nitrogen: parseFloat(document.getElementById('in-n')?.value || 45),
    phosphorus: parseFloat(document.getElementById('in-p')?.value || 22),
    potassium: parseFloat(document.getElementById('in-k')?.value || 110),
    ph: parseFloat(document.getElementById('in-ph')?.value || 6.4),
    ec: parseFloat(document.getElementById('in-ec')?.value || 1.2),
    moisture: parseFloat(document.getElementById('in-moisture')?.value || 42)
  };
  const data = await agroPost('/api/soil/analyze', payload);
  console.log('Soil Saved to DB:', data);
  return data;
};

// 2. GrainGuard QR Batch Save & Verify Hook (grain.html & buyer.html)
window.saveGrainBatchToDB = async function (batchData) {
  return await agroPost('/api/grain/analyze', batchData);
};

window.verifyGrainQRFromDB = async function (batchCode) {
  return await agroGet(`/api/grain/verify/${encodeURIComponent(batchCode)}`);
};

// 3. Insurance Claim Submit Hook (insurance.html)
window.submitClaimToDB = async function (claimData) {
  return await agroPost('/api/insurance/claims', claimData);
};

// 4. Unified RAG AI Chat Hook (All Assistant Tabs)
window.queryAgroRAG = async function (moduleName, questionText) {
  const res = await agroPost('/api/ai/rag-chat', {
    module: moduleName,
    question: questionText
  });
  return res.answer;
};