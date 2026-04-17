const ctx =
document.getElementById('profitChart');

new Chart(ctx, {

    type: 'line',

    data: {

        labels: [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May"
        ],

        datasets: [{

            label: "Profit",

            data: [
                20000,
                40000,
                35000,
                50000,
                60000
            ],

            borderColor: "green"

        }]

    }

});