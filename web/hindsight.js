const api = "/api";
const byId = (id) => document.getElementById(id);

async function getJson(path) {
  const response = await fetch(`${api}${path}`, { headers: { Accept: "application/json" } });
  if (!response.ok) throw new Error(`API returned ${response.status}`);
  return response.json();
}

async function loadStatus() {
  const health = byId("health");
  const scoreboard = byId("sb");
  try {
    const [healthData, scores] = await Promise.all([
      getJson("/health"),
      getJson("/scoreboard"),
    ]);
    health.textContent = `API ${healthData.status} · v${healthData.version}`;
    scoreboard.textContent = `Predictions: ${scores.total} · confirmed: ${scores.confirmed} · missed: ${scores.missed} · precision: ${Number(scores.precision).toFixed(2)}`;
  } catch (error) {
    health.textContent = "API unavailable";
    scoreboard.textContent = "Scoreboard unavailable";
    byId("status").textContent = error.message;
  }
}

async function loadArticle(event) {
  event.preventDefault();
  const id = Number(byId("article-id").value);
  const articlePanel = byId("article");
  const status = byId("status");
  status.textContent = "Loading article…";
  articlePanel.replaceChildren();
  try {
    const [article, predictionData] = await Promise.all([
      getJson(`/article/${id}`),
      getJson(`/predictions/${id}`),
    ]);
    const title = document.createElement("h2");
    title.textContent = article.title;
    const lead = document.createElement("p");
    lead.textContent = article.lead_text || "No article text is available in this prototype.";
    const attribution = document.createElement("small");
    attribution.textContent = article.attribution;
    const predictions = document.createElement("p");
    predictions.textContent = `${predictionData.predictions.length} predictions available`;
    articlePanel.append(title, lead, predictions, attribution);
    status.textContent = "Article loaded from the HINDSIGHT API.";
  } catch (error) {
    status.textContent = `Could not load article: ${error.message}`;
  }
}

function drawStableBackdrop() {
  const canvas = byId("map");
  const context = canvas.getContext("2d");
  canvas.width = window.innerWidth * window.devicePixelRatio;
  canvas.height = window.innerHeight * window.devicePixelRatio;
  context.scale(window.devicePixelRatio, window.devicePixelRatio);
  context.fillStyle = "#0b0d10";
  context.fillRect(0, 0, window.innerWidth, window.innerHeight);
  let seed = 7351;
  const random = () => {
    seed = (seed * 16807) % 2147483647;
    return (seed - 1) / 2147483646;
  };
  context.fillStyle = "#c9a227";
  for (let i = 0; i < 900; i += 1) {
    const alpha = 0.25 + random() * 0.65;
    context.globalAlpha = alpha;
    context.fillRect(random() * window.innerWidth, random() * window.innerHeight, 1.5, 1.5);
  }
  context.globalAlpha = 1;
}

byId("article-form").addEventListener("submit", loadArticle);
window.addEventListener("resize", drawStableBackdrop);
drawStableBackdrop();
loadStatus();
