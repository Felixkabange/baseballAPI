const API_BASE_URL = "http://127.0.0.1:5000";

// Fetch all players
export async function fetchPlayers(sortBy = "hits", order = "desc") {
  const response = await fetch(`${API_BASE_URL}/api/players?sort_by=${sortBy}&order=${order}`);
  if (!response.ok) throw new Error("Error fetching players");
  return response.json();
}

// Fetch a single player by ID
export async function fetchPlayerById(id) {
  const response = await fetch(`${API_BASE_URL}/api/players/${id}`);
  if (!response.ok) throw new Error(`Error fetching player ${id}`);
  return response.json();
}

// Update a player's data
export async function updatePlayer(id, updates) {
  const response = await fetch(`${API_BASE_URL}/api/players/${id}`, {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(updates),
  });
  if (!response.ok) throw new Error(`Error updating player ${id}`);
  return response.json();
}

// Fetch teams
export async function fetchTeams() {
  const response = await fetch(`${API_BASE_URL}/api/teams`);
  if (!response.ok) throw new Error("Error fetching teams");
  return response.json();
}

// Health check
export async function checkHealth() {
  const response = await fetch(`${API_BASE_URL}/health`);
  if (!response.ok) throw new Error("Health check failed");
  return response.json();
}
