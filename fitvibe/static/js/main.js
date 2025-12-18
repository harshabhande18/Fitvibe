/* ---------- WATER TRACKER ---------- */
let waterCount = 0;
const maxWater = 8;

function addWater() {
    if (waterCount < maxWater) {
        waterCount++;
        alert(`Water added! 💧 (${waterCount}/${maxWater})`);
    } else {
        alert("Daily water goal completed 🎉");
    }
}

/* ---------- BMI CALCULATOR ---------- */
function calculateBMI() {
    let weight = document.getElementById("weight").value;
    let height = document.getElementById("height").value;

    if (weight === "" || height === "") {
        alert("Please enter weight and height");
        return;
    }

    height = height / 100;
    let bmi = (weight / (height * height)).toFixed(2);

    document.getElementById("bmiResult").innerText = bmi;
}

/* ---------- CHART.JS WEIGHT GRAPH ---------- */
document.addEventListener("DOMContentLoaded", function () {
    const chartCanvas = document.getElementById("weightChart");

    if (chartCanvas) {
        new Chart(chartCanvas, {
            type: 'line',
            data: {
                labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
                datasets: [{
                    label: 'Weight (kg)',
                    data: [72, 71, 70, 69],
                    borderColor: '#00ffcc',
                    backgroundColor: 'rgba(0,255,204,0.1)',
                    borderWidth: 3,
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        labels: {
                            color: '#ffffff'
                        }
                    }
                },
                scales: {
                    x: {
                        ticks: { color: '#ffffff' }
                    },
                    y: {
                        ticks: { color: '#ffffff' }
                    }
                }
            }
        });
    }
});

/* ---------- HOVER EFFECT ---------- */
document.querySelectorAll(".card").forEach(card => {
    card.addEventListener("mouseenter", () => {
        card.style.transform = "translateY(-6px)";
    });
    card.addEventListener("mouseleave", () => {
        card.style.transform = "translateY(0)";
    });
});