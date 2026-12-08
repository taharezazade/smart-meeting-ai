# Frontend setup

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Windows PowerShell:
```powershell
Copy-Item .env.example .env
```

## Installed UI stack

- Tailwind CSS v4 through `@tailwindcss/vite`
- daisyUI v5
- `react-hot-toast` for notifications
- `iconsax-react` for icons
- CSS-based glass surfaces and motion utilities

## Iconsax

```jsx
import { Home, DocumentUpload } from "iconsax-react";

<Home size={22} color="currentColor" variant="Linear" />
```
