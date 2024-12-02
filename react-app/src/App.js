import React from 'react';
import { BrowserRouter as Router, Route, Routes } from 'react-router-dom';
import Home from './pages/Home';
import Album from './pages/Album';

function App() {
    return (
        <Router>
            <Routes>
                {/* Home page route */}
                <Route path="/" element={<Home/>} />

                {/* Album details route */}
                <Route path="/albums/:id" element={<Album/>} />
            </Routes>
        </Router>
    );
}

export default App;
