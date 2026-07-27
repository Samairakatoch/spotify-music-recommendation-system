async function recommendSongs() {

    console.log("Button clicked");

    const song = document.getElementById("songInput").value;

    console.log(song);

    if (song === "") {
        alert("Please enter a song name.");
        return;
    }

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/recommend?song=${encodeURIComponent(song)}`
        );

        console.log(response);

        const data = await response.json();

        console.log(data);

        let html = "";

        if (data.message) {

            html = `<h2>${data.message}</h2>`;

        } else {

            html = `<h2>Recommendations for "${data.input_song}"</h2>`;

            data.recommendations.forEach(song => {

                html += `
                    <div class="card">
                        <h3>${song.song}</h3>
                        <p><strong>Artist:</strong> ${song.artist}</p>
                        <p><strong>Album:</strong> ${song.album}</p>
                        <p><strong>Genre:</strong> ${song.genre}</p>
                        <p><strong>Popularity:</strong> ${song.popularity}</p>
                        <p><strong>Similarity:</strong> ${song.similarity_score}</p>
                    </div>
                `;

            });

        }

        console.log(html);

        document.getElementById("result").innerHTML = html;

        console.log("Updated");

    } catch (err) {

        console.log(err);
        alert(err);

    }

}