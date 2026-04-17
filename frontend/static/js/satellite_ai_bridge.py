
// ----------------------------
// 🌍 SATELLITE AI BRIDGE CORE
// CONNECTS AI + MAP + DRONES
// ----------------------------

let satelliteMap;
let farmMarkers = [];
let droneCircles = [];


// ----------------------------
// initMap = function () {
  map = new google.maps.Map(document.getElementById("map"), {
    center: { lat: -1.286389, lng: 36.817223 },
    zoom: 6,
    mapTypeId: "satellite"
  });

  registerMap(map); // 🔥 THIS CONNECTS AI SYSTEM
}
// ----------------------------
function registerMap(mapInstance) {
  satelliteMap = mapInstance;
}


// ----------------------------
// 🌾 RENDER FARM ZONES FROM AI DATA
// ----------------------------
function renderFarmZones(farms) {

  // clear old markers
  farmMarkers.forEach(m => m.setMap(null));
  farmMarkers = [];

  farms.forEach(farm => {

    const marker = new google.maps.Marker({
      position: { lat: farm.lat, lng: farm.lng },
      map: satelliteMap,
      title: farm.name,
      icon: {
        url: farm.health > 80
          ? "https://maps.google.com/mapfiles/ms/icons/green-dot.png"
          : farm.health > 50
          ? "https://maps.google.com/mapfiles/ms/icons/yellow-dot.png"
          : "https://maps.google.com/mapfiles/ms/icons/red-dot.png"
      }
    });

    farmMarkers.push(marker);
  });
}


// ----------------------------
// 🚁 VISUALIZE DRONE MISSIONS
// ----------------------------
function renderDroneMission(droneData) {

  const circle = new google.maps.Circle({
    strokeColor: "#00e5ff",
    strokeOpacity: 0.8,
    strokeWeight: 2,
    fillColor: "#00e5ff",
    fillOpacity: 0.15,
    map: satelliteMap,
    center: {
      lat: droneData.lat,
      lng: droneData.lng
    },
    radius: 30000
  });

  droneCircles.push(circle);

  // auto cleanup after mission ends
  setTimeout(() => {
    circle.setMap(null);
  }, 15000);
}


// ----------------------------
// 🤖 AI → MAP COMMAND INTERPRETER
// ----------------------------
async function processAIMapCommand(commandText) {

  const res = await fetch("/api/command", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ command: commandText })
  });

  const data = await res.json();

  const text = data.response.toLowerCase();

  // ----------------------------
  // DETECT MAP ACTIONS FROM AI RESPONSE
  // ----------------------------

  if (text.includes("sector")) {

    renderDroneMission({
      lat: -1.2 + Math.random() * 0.3,
      lng: 36.8 + Math.random() * 0.3
    });
  }

  if (text.includes("high risk") || text.includes("critical")) {

    alert("⚠️ FARM ALERT: High Risk Zone Detected");
  }

  return data.response;
}


// ----------------------------
// 🌍 AUTO SYNC LAYER (FUTURE LOOP)
// ----------------------------
setInterval(() => {

  // placeholder for future:
  // fetch real farm + drone + vision updates

  console.log("Satellite AI sync active...");

}, 15000);