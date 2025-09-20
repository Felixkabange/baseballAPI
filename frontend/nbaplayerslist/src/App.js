import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import PlayerList from "./components/PlayerList";
import PlayerDetail from "./components/PlayerDetail";
import { Container } from "@mui/material";

function App() {
  return (
    <Router>
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Routes>
          <Route path="/" element={<PlayerList />} />
          <Route path="/players/:id" element={<PlayerDetail />} />
        </Routes>
      </Container>
    </Router>
  );
}

export default App;
