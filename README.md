# Benard Okello | Portfolio

A geospatial portfolio showcasing selected projects in GIS, remote sensing, and web mapping.

[View the portfolio](https://benardokelloportfolio.vercel.app/)


## Esri Calcite components

Selected contact, project navigation and r?sum? buttons use actual Calcite web components. Icons use calcite-icon. Native form submit buttons, project filters and navigation links retain their existing HTML behavior.

The page loads Calcite 5.2 from the official Esri CDN at https://js.arcgis.com/calcite-components/5.2/. No npm build is required. The 5.2 release URL may receive patch updates. Internet access to the CDN is required for component registration and icon assets.

The Content Security Policy in vercel.json allows this versioned CDN path for component scripts, styles and assets. It retains the restrictions on inline scripts, framing and native form submission. Theme changes synchronize the calcite-mode-dark and calcite-mode-light classes with the portfolio theme.

Reference the [Esri setup guide](https://developers.arcgis.com/calcite-design-system/get-started/) when upgrading the components.
