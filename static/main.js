const API = "http://localhost:8000";
let current = null;
let timer = null;
let timeLeft = 30;


async function newTask() {
    const r = await fetch(API + "/task");
    const d = await r.json();

    current = d;
    document.getElementById("task").innerText = d.task;
    document.getElementById("result").innerText = "";
    document.getElementById("answer").value = "";


    startTimer(30);

    loadStats();
}


async function checkAnswer() {
    const ans = document.getElementById("answer").value;
    if (!current) return alert("Сначала нажмите новая задача");

    const r = await fetch(API + "/check", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            task_id: current.task_id,
            answer: ans
        })
    });

    const d = await r.json();

    document.getElementById("result").innerText = d.correct
        ? "Правильно! +" + d.points
        : "Неверно. Правильный ответ: " + d.correct_answer;

    stopTimer();
    loadStats();
}


function showHint() {
    if (!current) return alert("Нет задачи!");

    alert("Подсказка: внимательно посмотри на выражение. Попробуй упростить по шагам.");
}


function startTimer(sec) {
    stopTimer();

    timeLeft = sec;
    document.getElementById("timer").innerText = timeLeft;

    timer = setInterval(() => {
        timeLeft--;
        document.getElementById("timer").innerText = timeLeft;

        if (timeLeft <= 0) {
            stopTimer();
            document.getElementById("result").innerText = "Время вышло!";
        }
    }, 1000);
}

function stopTimer() {
    if (timer) {
        clearInterval(timer);
        timer = null;
    }
}


async function loadStats() {
    const r = await fetch(API + "/stats");
    const d = await r.json();

    const box = document.getElementById("stats");

    if (d.count === 0) {
        box.innerHTML = "Пока нет результатов";
        return;
    }

    let html = "<table border='1' cellpadding='4'><tr><th>Задача</th><th>Ответ</th><th>Правильный</th><th>Оценка</th></tr>";

    for (let row of d.rows) {
        html += `
            <tr>
                <td>${row.task_text}</td>
                <td>${row.user_answer}</td>
                <td>${row.correct_answer}</td>
                <td>${row.correct ? "Верно" : "Неверно"}</td>
            </tr>
        `;
    }

    html += "</table>";

    box.innerHTML = html;
}


document.getElementById("newTask").onclick = newTask;
document.getElementById("checkBtn").onclick = checkAnswer;
document.getElementById("hintBtn").onclick = showHint;

loadStats();
