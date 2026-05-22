# Modern UI Strategy: React Integration in Frappe

The `banking` app serves as a blueprint for modernizing the ERPNext user interface using React and modern frontend tools.

## 1. Tech Stack
- **Framework**: [React](https://react.dev/)
- **Build Tool**: [Vite](https://vitejs.dev/)
- **API Client**: [frappe-react-sdk](https://github.com/NagariaHussain/frappe-react-sdk)
- **Styling**: Tailwind CSS + Shadcn UI
- **Routing**: React Router

## 2. Integration Pattern

### Authentication
The React app checks for authentication by inspecting the `user_id` cookie. If the user is not logged in (and not in a development environment), it redirects to the Frappe login page:
```typescript
const userId = document.cookie?.split('; ').find(row => row.startsWith('user_id='))?.split('=')[1]?.trim()
const isLoggedIn = userId !== 'Guest'
if (!isLoggedIn) {
    window.location.href = '/login?redirect-to=/banking'
}
```

### Backend Communication
The `FrappeProvider` is used to wrap the application, providing context for API calls:
```tsx
<FrappeProvider
    siteName={window.frappe?.boot?.sitename}
    socketPort={import.meta.env.VITE_SOCKET_PORT}
>
    <App />
</FrappeProvider>
```

### Data Fetching
Use hooks from `frappe-react-sdk` to interact with DocTypes and Whitelisted methods.

## 3. Deployment
- The React app is located in a subdirectory (e.g., `banking/`).
- It is built into a set of static assets.
- Frappe serves these assets, and `hooks.py` defines the route to the modern UI:
```python
website_route_rules = [
    {"from_route": "/banking/<path:app_path>", "to_route": "banking"},
]
```

## 4. Recommendations for New Modules
1. **Directory Structure**: Create a dedicated directory for the new UI (e.g., `manufacturing-ui/`).
2. **Reuse Components**: Share UI components to maintain a consistent look and feel with the rest of ERPNext.
3. **API First**: Ensure all backend logic is accessible via whitelisted Python methods to support the decoupled frontend.
