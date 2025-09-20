import React from "react";
import { Link } from "react-router-dom";
import {
  Card,
  CardActionArea,
  CardContent,
  Typography,
  Box,
} from "@mui/material";

function PlayerCard({ player }) {
  return (
    <Card sx={{ height: "100%" }}>
      <CardActionArea component={Link} to={`/players/${player.id}`}>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            {player.player_name}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Position: {player.position}
          </Typography>
          <Box sx={{ mt: 1 }}>
            <Typography variant="body2">Hits: {player.hits}</Typography>
            <Typography variant="body2">HRs: {player.home_runs}</Typography>
          </Box>
        </CardContent>
      </CardActionArea>
    </Card>
  );
}

export default PlayerCard;
