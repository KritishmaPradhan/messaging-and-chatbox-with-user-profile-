// Inbox page JavaScript - Search functionality

document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('searchInput');
    const searchResults = document.getElementById('searchResults');
    let searchTimeout;

    if (searchInput) {
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.trim();

            if (query.length === 0) {
                searchResults.innerHTML = '';
                searchResults.classList.remove('active');
                return;
            }

            // Debounce search
            searchTimeout = setTimeout(() => {
                performSearch(query);
            }, 300);
        });

        // Close search results when clicking outside
        document.addEventListener('click', function(e) {
            if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
                searchResults.classList.remove('active');
            }
        });
    }

    function performSearch(query) {
        fetch(`/messaging/search/?q=${encodeURIComponent(query)}`)
            .then(response => response.json())
            .then(data => {
                displaySearchResults(data.results);
            })
            .catch(error => {
                console.error('Search error:', error);
            });
    }

    function displaySearchResults(results) {
        if (results.length === 0) {
            searchResults.innerHTML = '<div class="search-result-item">No connections found</div>';
            searchResults.classList.add('active');
            return;
        }

        const html = results.map(user => `
            <a href="/messaging/chat/${user.id}/" class="search-result-item">
                <strong>${user.full_name}</strong>
                <div style="font-size: 0.9rem; color: #95a5a6;">@${user.username}</div>
            </a>
        `).join('');

        searchResults.innerHTML = html;
        searchResults.classList.add('active');
    }
});
