const transcriptInput = document.getElementById("transcript");
const analyzeButton = document.getElementById("analyzeBtn");

transcriptInput.addEventListener("input", () => {
  document.getElementById("charCount").textContent =
    `${transcriptInput.value.length.toLocaleString()} / 20,000 characters`;
});

async function analyzeTranscript() {
  const transcript = transcriptInput.value.trim();
  const errorBox = document.getElementById("error");
  const resultBox = document.getElementById("result");
  errorBox.textContent = "";
  resultBox.classList.add("hidden");

  if (!transcript) {
    errorBox.textContent = "Please enter a transcript before analyzing.";
    return;
  }

  analyzeButton.disabled = true;
  analyzeButton.textContent = "Analyzing...";
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({transcript})
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Analysis failed. Please try again.");
    }
    showResult(data);
    await loadDashboard();
  } catch (error) {
    errorBox.textContent = error.message;
  } finally {
    analyzeButton.disabled = false;
    analyzeButton.innerHTML = 'Analyze transcript <span>→</span>';
  }
}

function showResult(data) {
  const box = document.getElementById("result");
  const findings = data.findings.length
    ? data.findings.map(item => `
      <div class="finding">
        <strong>${escapeHtml(item.category)} · ${escapeHtml(item.severity.toUpperCase())}</strong>
        <small>Evidence: ${item.evidence.map(escapeHtml).join(", ")}</small>
      </div>`).join("")
    : '<div class="finding">No configured safety rule matched this transcript.</div>';

  box.innerHTML = `
    <div class="result-top">
      <div><div class="eyebrow">ANALYSIS RESULT</div><div class="risk ${data.risk_level}">${escapeHtml(data.risk_level)} risk · ${escapeHtml(data.status)}</div></div>
      <div class="score">${data.risk_score}<span style="font-size:11px;color:#888"> / 100</span></div>
    </div>
    ${findings}
    <p class="review-note">${escapeHtml(data.review_note)}</p>`;
  box.classList.remove("hidden");
}

async function loadDashboard() {
  try {
    const [statsResponse, historyResponse] = await Promise.all([
      fetch("/api/stats"), fetch("/api/history?limit=20")
    ]);
    if (!statsResponse.ok || !historyResponse.ok) throw new Error("Could not load dashboard data.");
    const stats = await statsResponse.json();
    const history = await historyResponse.json();
    document.getElementById("totalCalls").textContent = stats.total_calls;
    document.getElementById("safeCalls").textContent = stats.safe_calls;
    document.getElementById("flaggedCalls").textContent = stats.flagged_calls;
    document.getElementById("highRiskCalls").textContent = stats.high_risk_calls;

    const body = document.getElementById("historyBody");
    if (!history.length) {
      body.innerHTML = '<tr><td colspan="5" class="empty">No analyses yet. Add a transcript above to begin.</td></tr>';
      return;
    }
    body.innerHTML = history.map(item => `
      <tr>
        <td>#${item.id}</td>
        <td>${escapeHtml(item.transcript_preview)}</td>
        <td><span class="risk-pill ${item.risk_level}">${item.risk_score} · ${item.risk_level}</span></td>
        <td>${escapeHtml(item.status)}</td>
        <td>${new Date(item.created_at).toLocaleString()}</td>
      </tr>`).join("");
  } catch (error) {
    document.getElementById("error").textContent = error.message;
  }
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

loadDashboard();
