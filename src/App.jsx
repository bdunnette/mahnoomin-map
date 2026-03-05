import React from 'react';
import { MapPin, Sprout, Info } from 'lucide-react';
import MapComponent from './components/MapComponent';
import './index.css';

function App() {
  return (
    <div className="app-container">
      <header className="header">
        <div className="brand">
          <Sprout size={32} />
          <h1>Mahnoomin Maps</h1>
        </div>
        <div className="brand" style={{ gap: '0.5rem', opacity: 0.9 }}>
          <MapPin size={20} />
          <span>Minnesota Trails</span>
        </div>
      </header>

      <main className="main-content">
        <section className="intro">
          <h2>Protecting the Sacred Grain</h2>
          <p>
            Mahnoomin (wild rice) holds immense cultural, spiritual, and ecological significance in Minnesota.
            This interactive map highlights historical and active mahnoomin habitats, helping track environmental
            health and preservation efforts across different counties.
          </p>
        </section>

        <section className="map-section">
          <MapComponent />
        </section>
      </main>
    </div>
  );
}

export default App;
