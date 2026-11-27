
const search = document.getElementById("search");

search.addEventListener("input", async function () {

    const response = await fetch(
        `/api/games?search=${encodeURIComponent(search.value)}`
    );

    const games = await response.json();

    const gameList = document.getElementById("gameList");

    gameList.innerHTML = "";

    games.forEach(game => {

        gameList.innerHTML += `
            <div class="game-card">

                <a href="/game/${game.id}">
                    <img
                        src="${escapeHTML(game.image)}"
                        alt="${escapeHTML(game.name)}"
                        class="game-cover"
                    >
                </a>

                <div class="game-card-content">

                    <h3>
                        <a href="/game/${game.id}">
                            ${escapeHTML(game.name)}
                        </a>
                    </h3>

                    <p>${escapeHTML(game.category)}</p>

                    <p>${escapeHTML(game.platform)}</p>

                    <a href="/game/${game.id}"
                       class="details-button">
                        VIEW DETAILS →
                    </a>

                </div>

            </div>
        `;

    });

    document.getElementById("noResults").style.display =
        games.length === 0 ? "block" : "none";

});


function escapeHTML(value) {

    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);

}
