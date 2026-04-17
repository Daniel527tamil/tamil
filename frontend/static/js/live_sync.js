
// ----------------------------
// 🌍 LIVE SYSTEM SYNC ENGINE
// CONNECTS DASHBOARD TO BACKEND STATE
// ----------------------------

async function fetchState() {
  try {
    const res = await fetch("/api/state");
    return await res.json();
  } catch (err) {
    console.log("State sync failed");
    return null;
  }
}


// ----------------------------
// 🧠 UPDATE AI PANEL
// ----------------------------
function updateAI(state) {
  if (!state.latest_ai) return;

  const aiBox = document.getElementById("aiOutput");
  aiBox.innerHTML = state.latest_ai;
}


// ----------------------------
// 🌦️ UPDATE WEATHER
// ----------------------------
function updateWeather(state) {
  if (!state.weather) return;

  const w = state.weather;
  const box = document.getElementById("weather");

  box.innerText = `${w.temp || "--"}°C | ${w.condition || "N/A"}`;
}


// ----------------------------
// 🚨 UPDATE ALERTS
// ----------------------------
function updateAlerts(state) {
  if (!state.alerts) return;

  const alertCount = state.alerts.length;

  let alertBox = document.getElementById("alertBox");

  if (!alertBox) {
    alertBox = document.createElement("div");
    alertBox.id = "alertBox";
    alertBox.style.position = "absolute";
    alertBox.style.top = "10px";
    alertBox.style.right = "10px";
    alertBox.style.background = "rgba(255,0,0,0.2)";
    alertBox.style.border = "1px solid red";
    alertBox.style.padding = "10px";
    document.body.appendChild(alertBox);
  }

  alertBox.innerHTML = `🚨 Alerts: ${alertCount}`;
}


// ----------------------------
// 🚁 UPDATE DRONES (DISPLAY ONLY)
// ----------------------------
function updateDrones(state) {
  const drones = state.drones;
  if (!drones) return;

  console.log("DRONES UPDATE:", drones);
}


// ----------------------------
// 🔄 MAIN LOOP
// ----------------------------
async function syncLoop() {

  const state = await fetchState();
  if (!state) return;

  updateAI(state);
  updateWeather(state);
  updateAlerts(state);
  updateDrones(state);
}


// run every 2 seconds
setInterval(syncLoop, 2000);

// initial load
syncLoop();