document.addEventListener('DOMContentLoaded', () => {
    fetch('/api/queries')
        .then(response => response.json())
        .then(data => {
            const queriesDiv = document.getElementById('queries');
            queriesDiv.innerHTML = '<h2>Queries</h2><ul>' + data.map(q => `<li>${q.domain} - ${q.response}</li>`).join('') + '</ul>';
        });

    fetch('/monitoring/threats')
        .then(response => response.json())
        .then(data => {
            const threatsDiv = document.getElementById('threats');
            threatsDiv.innerHTML = '<h2>Threats</h2><ul>' + data.map(t => `<li>${t}</li>`).join('') + '</ul>';
        });
});