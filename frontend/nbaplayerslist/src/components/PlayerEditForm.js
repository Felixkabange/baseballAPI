import React, { useState } from "react";
import { updatePlayer } from "../api";
import {
  Box,
  TextField,
  Button,
  Stack,
} from "@mui/material";
import { useNavigate } from "react-router-dom";

function PlayerEditForm({ player, onUpdated }) {
  const [formData, setFormData] = useState({
    player_name: player.player_name,
    position: player.position,
    hits: player.hits,
    home_runs: player.home_runs,
    description: player.description,
  });

  const navigate = useNavigate();

  function handleChange(e) {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  }

  async function handleSubmit(e) {
    e.preventDefault();
    const updated = await updatePlayer(player.id, formData);
    onUpdated(updated.player); // Update parent state
    navigate(`/players/${player.id}`); // ✅ Go back to PlayerDetail page
  }

  return (
    <Box component="form" onSubmit={handleSubmit}>
      <Stack spacing={2}>
        <TextField
          label="Name"
          name="player_name"
          value={formData.player_name}
          onChange={handleChange}
          fullWidth
        />
        <TextField
          label="Position"
          name="position"
          value={formData.position}
          onChange={handleChange}
          fullWidth
        />
        <TextField
          label="Hits"
          name="hits"
          type="number"
          value={formData.hits}
          onChange={handleChange}
          fullWidth
        />
        <TextField
          label="Home Runs"
          name="home_runs"
          type="number"
          value={formData.home_runs}
          onChange={handleChange}
          fullWidth
        />
        <TextField
          label="Description"
          name="description"
          value={formData.description}
          onChange={handleChange}
          fullWidth
          multiline
          rows={3}
        />
        <Button type="submit" variant="contained">
          Save Changes
        </Button>
      </Stack>
    </Box>
  );
}

export default PlayerEditForm;
