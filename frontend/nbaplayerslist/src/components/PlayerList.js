import React, { useEffect, useState } from "react";
import { fetchPlayers } from "../api";
import PlayerCard from "./PlayerCard";
import {
  Box,
  Grid,
  Typography,
  FormControl,
  Select,
  MenuItem,
  IconButton,
} from "@mui/material";
import SortIcon from "@mui/icons-material/Sort";

function PlayerList() {
  const [players, setPlayers] = useState([]);
  const [sortBy, setSortBy] = useState("hits");
  const [order, setOrder] = useState("desc");

  useEffect(() => {
    fetchPlayers(sortBy, order).then(data => setPlayers(data.players));
  }, [sortBy, order]);

  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" gutterBottom>
        Baseball Players
      </Typography>

      {/* Sorting Controls */}
      <Box sx={{ display: "flex", alignItems: "center", mb: 3 }}>
        <FormControl size="small" sx={{ mr: 2 }}>
          <Select value={sortBy} onChange={e => setSortBy(e.target.value)}>
            <MenuItem value="hits">Hits</MenuItem>
            <MenuItem value="hrs">Home Runs</MenuItem>
          </Select>
        </FormControl>

        <IconButton onClick={() => setOrder(order === "asc" ? "desc" : "asc")}>
          <SortIcon />
        </IconButton>
        <Typography variant="body2">
          {order === "asc" ? "Ascending" : "Descending"}
        </Typography>
      </Box>

      {/* Player Grid */}
      <Grid container spacing={2}>
        {players.map(player => (
          <Grid item xs={12} sm={6} md={4} lg={3} key={player.id}>
            <PlayerCard player={player} />
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}

export default PlayerList;
