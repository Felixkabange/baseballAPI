import React, { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { fetchPlayerById } from "../api";
import PlayerEditForm from "./PlayerEditForm";
import {
  Box,
  Button,
  Typography,
  Paper,
  Divider,
} from "@mui/material";

function PlayerDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [player, setPlayer] = useState(null);
  const [editing, setEditing] = useState(false);

  useEffect(() => {
    fetchPlayerById(id).then(setPlayer);
  }, [id]);

  if (!player) return <Typography>Loading player...</Typography>;

  return (
    <Box sx={{ p: 3 }}>
      <Button variant="outlined" onClick={() => navigate("/")}>
        ⬅ Back
      </Button>

      <Paper sx={{ p: 3, mt: 2 }}>
        <Typography variant="h5" gutterBottom>
          {player.player_name}
        </Typography>
        <Typography variant="body1">Position: {player.position}</Typography>
        <Typography variant="body1">Hits: {player.hits}</Typography>
        <Typography variant="body1">Home Runs: {player.home_runs}</Typography>

        <Divider sx={{ my: 2 }} />

        <Typography variant="body2" color="text.secondary">
          {player.description}
        </Typography>

        <Button
          sx={{ mt: 2 }}
          variant="contained"
          onClick={() => setEditing(!editing)}
        >
          {editing ? "Cancel Edit" : "Edit Player"}
        </Button>

        {editing && (
          <Box sx={{ mt: 2 }}>
            <PlayerEditForm player={player} onUpdated={setPlayer} />
          </Box>
        )}
      </Paper>
    </Box>
  );
}

export default PlayerDetail;
