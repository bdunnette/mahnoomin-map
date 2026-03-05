import React, { useEffect, useState } from 'react';
import { MapContainer, TileLayer, GeoJSON, Popup, LayersControl } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

import iconUrl from 'leaflet/dist/images/marker-icon.png';
import iconRetinaUrl from 'leaflet/dist/images/marker-icon-2x.png';
import shadowUrl from 'leaflet/dist/images/marker-shadow.png';

// Fix for leaflet markers
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
    iconRetinaUrl,
    iconUrl,
    shadowUrl,
});

const { BaseLayer, Overlay } = LayersControl;

const MapComponent = () => {
    const [geoData, setGeoData] = useState(null);
    const [loading, setLoading] = useState(true);
    const minnesotaCenter = [46.7296, -94.6859];

    useEffect(() => {
        // In a real app we might fetch from a URL, here we can import the JSON
        // but since it's large we'll use fetch from the public path or just dynamic import
        import('../data/wild_rice_locations.json')
            .then(data => {
                setGeoData(data.default || data);
                setLoading(false);
            })
            .catch(err => {
                console.error("Error loading GeoJSON:", err);
                setLoading(false);
            });
    }, []);

    const onEachFeature = (feature, layer) => {
        if (feature.properties) {
            const { display_name, source } = feature.properties;
            layer.bindPopup(`
        <div class="popup-content">
          <h3>${display_name || 'Unnamed Location'}</h3>
          <p><strong>Source:</strong> ${source.toUpperCase()}</p>
        </div>
      `);
        }
    };

    const geojsonStyle = (feature) => {
        switch (feature.properties.source) {
            case 'pca': return { color: "#10b981", weight: 2, fillOpacity: 0.5 };
            case 'dnr_presence': return { color: "#3b82f6", weight: 2, fillOpacity: 0.5 };
            case 'dot': return { color: "#f59e0b", weight: 2, fillOpacity: 0.5 };
            default: return { color: "#6b7280", weight: 2, fillOpacity: 0.5 };
        }
    };

    if (loading) {
        return (
            <div className="loading-overlay">
                <div className="spinner"></div>
                <p>Loading Mahnoomin Data...</p>
            </div>
        );
    }

    return (
        <div className="map-wrapper">
            <MapContainer
                center={minnesotaCenter}
                zoom={7}
                scrollWheelZoom={true}
                className="map-container"
            >
                <LayersControl position="topright">
                    <BaseLayer checked name="OpenStreetMap">
                        <TileLayer
                            attribution='&copy; <a href="https://www.openstreetmap.org/">OpenStreetMap</a> contributors'
                            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                        />
                    </BaseLayer>
                    <BaseLayer name="Satellite">
                        <TileLayer
                            attribution='&copy; Esri'
                            url="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
                        />
                    </BaseLayer>

                    <Overlay checked name="Wild Rice Locations">
                        {geoData && (
                            <GeoJSON
                                data={geoData}
                                style={geojsonStyle}
                                onEachFeature={onEachFeature}
                            />
                        )}
                    </Overlay>
                </LayersControl>
            </MapContainer>
        </div>
    );
};

export default MapComponent;
