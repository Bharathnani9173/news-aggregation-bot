async function fetchNews() {
    const category = document.getElementById('category').value;
    try {
        const response = await fetch(`/news?category=${category}`);
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        const articles = await response.json();
        if (articles.error) {
            throw new Error(articles.error);
        }
        displayNews(articles);
        // Update timestamp
        const now = new Date();
        document.getElementById('last-updated').textContent = `Last updated: ${now.toLocaleString()}`;
    } catch (error) {
        console.error('Error fetching news:', error);
        const container = document.getElementById('news-container');
        container.innerHTML = `<p style="color: red;">ERROR: ${error.message}</p>`;
    }
}

function displayNews(articles) {
    const container = document.getElementById('news-container');
    container.innerHTML = ''; // Clear previous content
    articles.forEach(article => {
        const newsCard = document.createElement('div');
        newsCard.className = 'news-card';
        newsCard.innerHTML = `
            ${article.urlToImage ? `<img src="${article.urlToImage}" alt="${article.title}" style="width: 100%; height: auto; border-radius: 8px; margin-bottom: 10px;">` : ''}
            <h2>${article.title}</h2>
            <p>${article.description || 'No description available'}</p>
            <a href="${article.url}" target="_blank">Read more</a>
        `;
        container.appendChild(newsCard);
    });
}

// Load news when the page loads
window.onload = fetchNews;