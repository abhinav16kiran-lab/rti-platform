# Frontend

React 19 + Vite + Tailwind CSS. See the [main README](../README.md) for the full project.

```bash
npm install
npm run dev      # http://localhost:5173
npm run build    # production build into dist/
```

The app calls the API at `http://<current host>:5000/api`. To point it somewhere else, set `VITE_API_BASE_URL`:

```bash
VITE_API_BASE_URL=https://api.example.com/api npm run build
```

All pages live in `src/App.jsx`.
