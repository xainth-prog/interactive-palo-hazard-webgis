# Palo, Leyte Hazard & Evacuation WebGIS

Final project for Advanced ICT for Geodetic Engineering. The map shows six flood areas, six landslide areas, and three evacuation sites in Palo, Leyte. Palo Municipal Hall serves as a reference point. Use the search and filters to explore the map, or enable location to compare straight-line distances to the listed sites.

[Open the live map](https://xainth-prog.github.io/palo-hazard-webgis/)

## Run locally

From the project folder, run `python -m http.server 8765` and open [http://127.0.0.1:8765/](http://127.0.0.1:8765/). The map libraries and basemaps require an internet connection.

## Data sources

- Hazard areas are samples from the NOAH [100-year rainfall flood layer](https://services1.arcgis.com/RTK5Unh1Z71JKIiR/ArcGIS/rest/services/Leyte_Initial_Hazard_Mapping/FeatureServer/2) and [landslide susceptibility layer](https://services1.arcgis.com/RTK5Unh1Z71JKIiR/ArcGIS/rest/services/Leyte_Initial_Hazard_Mapping/FeatureServer/3).
- Evacuation sites come from the [DSWD report on January 2017 flooding](https://old.dswd.gov.ph/dswd-in-tacloban-monitoring-status-of-evacuees-from-flashfloods-in-region-8/). Coordinates are from OpenStreetMap via Mapcarta. Check with Palo MDRRMO for current shelter availability and evacuation routes.

The map loads [hazard.geojson](data/hazard.geojson). After editing [hazard.csv](data/hazard.csv), run `python convert_data.py` to regenerate it.
