import { Link, Outlet } from "react-router-dom";
import { useAuth } from "../features/auth/AuthContext";

export function PublicLayout() {
  const { isAuthenticated } = useAuth();
  return (
    <div className="flex min-h-full flex-col">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4">
          <Link to="/" className="text-lg font-bold text-brand-600">
            Dashboard
          </Link>
          <nav className="flex items-center gap-4 text-sm">
            {isAuthenticated ? (
              <Link to="/app" className="font-medium text-brand-600 hover:underline">
                Go to app
              </Link>
            ) : (
              <>
                <Link to="/login" className="text-slate-600 hover:text-slate-900">
                  Login
                </Link>
                <Link
                  to="/register"
                  className="rounded-lg bg-brand-600 px-3 py-1.5 font-medium text-white hover:bg-brand-700"
                >
                  Sign up
                </Link>
              </>
            )}
          </nav>
        </div>
      </header>
      <main className="flex-1">
        <Outlet />
      </main>
      <footer className="border-t border-slate-200 bg-white py-6 text-center text-sm text-slate-400">
        © 2026 Dashboard. Built with FastAPI + React.
      </footer>
    </div>
  );
}
