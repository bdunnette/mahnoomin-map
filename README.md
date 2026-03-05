# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:


- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Babel](https://babeljs.io/) (or [oxc](https://oxc.rs) when used in [rolldown-vite](https://vite.dev/guide/rolldown)) for Fast Refresh
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/) for Fast Refresh

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

## Deployment

This project is configured to deploy to GitHub Pages via GitHub Actions.

### Setup

1. Push this project to a GitHub repository named `mahnoomin-map`.
2. On GitHub, navigate to **Settings > Pages**.
3. Under **Build and deployment > Source**, select **GitHub Actions**.

The workflow in `.github/workflows/deploy.yml` will automatically build and deploy the app whenever you push to the `main` branch.

### Data Updates

A second workflow, `.github/workflows/update-data.yml`, runs every Sunday at midnight. It:
1. Downloads the latest GeoPackage datasets from the Minnesota Geospatial Commons.
2. Processes and simplifies the data using Python.
3. Commits the updated `wild_rice_locations.json` back to the repository.
4. Since it pushes to the `main` branch, it automatically triggers a fresh deployment.
