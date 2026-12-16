# Palo, Leyte Hazard & Evacuation WebGIS

Final project for Advanced ICT for Geodetic Engineering. The municipality of Palo, Leyte is the study area. The map contains 15 features: six flood polygons, six landslide polygons, and three evacuation facilities reported in use during a past flood. The Palo Municipal Hall is plotted separately as the reference point.

## Run the map

From the project folder, run the following command and open http://127.0.0.1:8765/.

```sh
python -m http.server 8765
```

Leaflet and both raster basemaps load over the internet. The page fetches the external GeoJSON over HTTP or HTTPS.

## Data and interpretation

- The [Palo flood layer](https://services1.arcgis.com/RTK5Unh1Z71JKIiR/ArcGIS/rest/services/Leyte_Initial_Hazard_Mapping/FeatureServer/2) is the NOAH 100-year rainfall return scenario. The [Palo landslide layer](https://services1.arcgis.com/RTK5Unh1Z71JKIiR/ArcGIS/rest/services/Leyte_Initial_Hazard_Mapping/FeatureServer/3) is the NOAH landslide susceptibility layer. The source renderers map codes 1, 2, and 3 to Low, Moderate, and High. The class describes modeled susceptibility. The 100-year scenario is a modeled event with an annual exceedance probability of approximately 1%.
- Two polygon components per class and hazard were selected from the ArcGIS GeoJSON results and simplified for the course map. The CSV identifies the source layer, OBJECTID, and zero-based component position in the query result. The area names describe their approximate positions within the study area. Popups report WGS 84 polygon centroids, which may fall outside irregular polygons. The map shows a sample of the source coverage.
- [DSWD reported the evacuation facilities](https://old.dswd.gov.ph/dswd-in-tacloban-monitoring-status-of-evacuees-from-flashfloods-in-region-8/) during January 2017 flooding. Facility coordinates and the municipal hall position are from OpenStreetMap via Mapcarta and linked in the map. The CSV's `Safe` category identifies shelter symbols for the assignment. It represents a facility type in this dataset. Current designation, activation, suitability and capacity require confirmation with Palo MDRRMO.
- The nearby-site tool compares straight-line distances using the device's location. The dashed line marks that distance. Follow official evacuation instructions for routing and current availability.

The raw project table is [hazard.csv](data/hazard.csv). The geometry column holds polygon rings in longitude/latitude order. Shelter rows use the separate longitude and latitude columns. Regenerate [hazard.geojson](data/hazard.geojson) after a CSV change with `python convert_data.py`.

## Course modules

| Module | Implementation |
| --- | --- |
| 1. Web fundamentals | Semantic HTML5 and deferred Leaflet and app scripts in `index.html` |
| 2. CSS basics | Typography, status colors, popups and legend in `style.css` |
| 3. Layout and box model | Responsive flex workspace and explicitly sized, bordered map |
| 4. Leaflet | `L.map()` centered on Palo, with the full dataset fitted after loading |
| 5. Raster basemaps | OpenStreetMap and Esri World Imagery with `L.control.layers()` |
| 6. Coordinate variables | Municipal Hall latitude and longitude, plotted with `L.marker()` |
| 7. GeoJSON | WGS 84 FeatureCollection with polygon and point geometries |
| 8. CSV conversion | Raw CSV and reproducible `convert_data.py` converter |
| 9. Load GeoJSON | Relative `fetch()` and `L.geoJSON()` |
| 10. Popups | `onEachFeature` and `bindPopup()` show attributes and source links |
| 11. Conditional styling | Red, amber, green, and blue styles with a matching legend |
| 12. Capstone | Search, type and risk filters, reset, and straight-line distance comparison |
| 13. GitHub Pages | Static entry point, relative asset paths, and `.nojekyll` for branch publishing |

## GitHub Pages

Push the project folder to a public GitHub repository. In **Settings → Pages**, choose **Deploy from a branch**, select **main** and **/(root)**, and save. Open the URL displayed under Pages and check both basemaps, the 15-feature count, a popup, and the dataset links.
