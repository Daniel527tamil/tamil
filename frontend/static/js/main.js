
// ----------------------------
// 🤖 TAMIL AI COMMAND ENGINE (FRONTEND)
// ----------------------------

async function sendCommand() {
  const input = document.getElementById("cmd");
  const output = document.getElementById("aiOutput");

  const command = input.value.trim();
  if (!command) return;

  // Show user command instantly
  output.innerHTML += `\n> COMMAND: ${command}\n`;

  try {
    const res = await fetch("/api/command", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ command })
    });

    const data = await res.json();

    output.innerHTML += `\nTAMIL AI RESPONSE:\n${data.response}\n\n`;

    output.scrollTop = output.scrollHeight;

  } catch (err) {
    output.innerHTML += "\nSYSTEM ERROR: AI CORE OFFLINE\n";
  }

  input.value = "";
}


// ----------------------------
// 🌦️ WEATHER REFRESH ENGINE
// ----------------------------

async function refreshWeather() {
  try {
    const res = await fetch("/api/weather?location=Nairobi");
    const data = await res.json();

    const weatherBox = document.getElementById("weather");

    weatherBox.innerText =
      `${data.weather.temperature}°C | ${data.weather.condition} | ${data.weather.humidity}% humidity`;

  } catch (err) {
    console.log("Weather update failed");
  }
}


// ----------------------------
// 🚁 DRONE CONTROL ENGINE
// ----------------------------

async function sendDroneCommand(action) {

  try {
    const res = await fetch("/api/drones", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ action })
    });

    const data = await res.json();

    document.getElementById("aiOutput").innerHTML +=
      `\nDRONE SYSTEM:\n${JSON.stringify(data.result, null, 2)}\n`;

  } catch (err) {
    console.log("Drone system error");
  }
}


// ----------------------------
// 🌾 QUICK COMMAND SHORTCUTS
// ----------------------------

function scanCrops() {
  sendCommandWithText("scan all crop fields");
}

function deployDrones() {
  sendDroneCommand("deploy scan mission sector alpha");
}

function recallDrones() {
  sendDroneCommand("recall all drones");
}


// helper
function sendCommandWithText(text) {
  document.getElementById("cmd").value = text;
  sendCommand();
}


// ----------------------------
// 🔄 AUTO REFRESH SYSTEM
// ----------------------------

setInterval(() => {
  refreshWeather();
}, 10000);


// initial load
refreshWeather();