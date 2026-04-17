/* ---------------- CREATE DELIVERY ---------------- */

async function createDelivery() {

    const order_id =
        document.getElementById("order_id").value;

    const driver =
        document.getElementById("driver").value;

    const pickup =
        document.getElementById("pickup").value;

    const dropoff =
        document.getElementById("dropoff").value;

    const res = await fetch("/delivery/create", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            order_id,
            driver,
            pickup,
            dropoff
        })

    });

    const data = await res.json();

    document.getElementById("logOutput").innerHTML =
        `<pre>${JSON.stringify(data, null, 2)}</pre>`;
}


/* ---------------- UPDATE DELIVERY ---------------- */

async function updateDelivery() {

    const delivery_id =
        document.getElementById("delivery_id").value;

    const status =
        document.getElementById("status").value;

    const res = await fetch("/delivery/status", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            delivery_id,
            status
        })

    });

    const data = await res.json();

    document.getElementById("logOutput").innerHTML =
        `<pre>${JSON.stringify(data, null, 2)}</pre>`;
}