// Connections page JavaScript - Search and filter

document.addEventListener('DOMContentLoaded', function() {
    const connectionSearch = document.getElementById('connectionSearch');
    const connectionsGrid = document.getElementById('connectionsGrid');
    
    if (connectionSearch && connectionsGrid) {
        const allConnections = Array.from(connectionsGrid.querySelectorAll('.connection-card'));
        
        connectionSearch.addEventListener('input', function() {
            const query = this.value.toLowerCase().trim();
            
            allConnections.forEach(card => {
                const name = card.querySelector('h3').textContent.toLowerCase();
                const username = card.querySelector('.connection-username').textContent.toLowerCase();
                
                if (name.includes(query) || username.includes(query)) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });
            
            // Show "no results" message if all cards are hidden
            const visibleCards = allConnections.filter(card => card.style.display !== 'none');
            
            let noResultsMsg = connectionsGrid.querySelector('.no-results-message');
            
            if (visibleCards.length === 0 && query.length > 0) {
                if (!noResultsMsg) {
                    noResultsMsg = document.createElement('div');
                    noResultsMsg.className = 'empty-state no-results-message';
                    noResultsMsg.innerHTML = `
                        <div class="empty-icon">🔍</div>
                        <h2>No connections found</h2>
                        <p>Try searching with a different name or username</p>
                    `;
                    connectionsGrid.appendChild(noResultsMsg);
                }
            } else if (noResultsMsg) {
                noResultsMsg.remove();
            }
        });
    }
});
