import { Navigate, Outlet, useLocation } from 'react-router-dom';
import { getAccessToken } from '../services/api';

export default function ProtectedRoute({ children, isLoading = false }) {
  const location = useLocation();

  if (isLoading) {
    return <p className="state-message" role="status" data-testid="protected-route-loading">Checking your session…</p>;
  }

  if (!getAccessToken()) {
    return <Navigate to="/login" replace state={{ from: location }} />;
  }

  return children || <Outlet />;
}
