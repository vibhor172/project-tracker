import { Navigate, Outlet } from "react-router-dom";
import { LoadingState } from "../../components/States";
import { useAuth } from "./AuthContext";

export function ProtectedRoute() {
  const { isAuthenticated, loading } = useAuth();
  if (loading) return <LoadingState label="Authenticating…" />;
  if (!isAuthenticated) return <Navigate to="/login" replace />;
  return <Outlet />;
}
