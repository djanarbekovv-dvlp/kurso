const API = "http://localhost:8000";
let current = null;

async function newTask() {
    const r = await fetch(API + "/task");
    const d = await r.json();
    current = d;
    document.getElementById("task").innerText = d.task;
    document.getElementById("result").innerText = "";
    document.getElementById("answer").value = "";
}

async function checkAnswer() {
    const ans = document.getElementById("answer").value;
    if(!current) return alert("Сначала новая задача");

    const r = await fetch(API + "/check", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({task_id: current.task_id, answer: ans})
    });

    const d = await r.json();
    document.getElementById("result").innerText = d.correct
        ? "Правильно! +" + d.points
        : "Неверно. Правильный: " + d.correct_answer;
}
