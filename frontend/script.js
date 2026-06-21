async function getJobs() {

    let skills = document.getElementById("skills").value;

    console.log("Skills:", skills);

    let response = await fetch("http://127.0.0.1:5000/recommend", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            skills: skills
        })
    });

    let data = await response.json();

    console.log("API Data:", data);

    let resultsDiv = document.getElementById("results");

    let output = "";

    data.forEach(job => {
        output += `
        <div class="job-card">
            <h2>${job.title}</h2>
            <p>🏢 ${job.company}</p>
            <p>📊 Score: ${job.score}</p>
            <p>🧠 ${job.skills}</p>
        </div>
        `;
    });

    resultsDiv.innerHTML = output;
}