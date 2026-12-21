import { useState } from 'react';
import { BrowserRouter, Link, Navigate, NavLink, Route, Routes, useNavigate } from 'react-router-dom';
import ArtifactReview from './components/ArtifactReview';
import BriefForm from './components/BriefForm';
import FactReview from './components/FactReview';
import ProtectedRoute from './components/ProtectedRoute';
import SourceUpload from './components/SourceUpload';
import StorylineReview from './components/StorylineReview';
import { AuthProvider, useAuth } from './context/AuthContext';
import JobDetail from './pages/JobDetail';
import JobList from './pages/JobList';
import Login from './pages/Login';
import PasswordReset from './pages/PasswordReset';
import Signup from './pages/Signup';

function BrandMark() {
  return (
    <svg className="brand-mark" viewBox="0 0 32 32" role="img" aria-label="PPTAgent7 mark">
      <path d="M5 6.5A2.5 2.5 0 0 1 7.5 4h17A2.5 2.5 0 0 1 27 6.5v19a2.5 2.5 0 0 1-2.5 2.5h-17A2.5 2.5 0 0 1 5 25.5z" fill="none" stroke="currentColor" strokeWidth="2" />
      <path d="M10 11h12M10 16h8M10 21h5" fill="none" stroke="currentColor" strokeLinecap="round" strokeWidth="2" />
      <path d="m21 19 2 2 4-5" fill="none" stroke="currentColor" strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" />
    </svg>
  );
}

function AppHeader() {
  const { isAuthenticated, signOut } = useAuth();
  const navigate = useNavigate();
  const [signingOut, setSigningOut] = useState(false);

  const handleSignOut = async () => {
    setSigningOut(true);
    try {
      await signOut();
    } finally {
      setSigningOut(false);
      navigate('/login', { replace: true });
    }
  };

  return (
    <header className="app-header">
      <Link className="brand" to={isAuthenticated ? '/jobs' : '/login'} aria-label="PPTAgent7 home" data-testid="brand-home">
        <BrandMark />
        <span>PPTAgent7</span>
      </Link>
      <nav className="app-navigation" aria-label="Main navigation">
        {isAuthenticated ? (
          <>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/jobs" end data-testid="nav-presentations">Presentations</NavLink>
            <button className="text-button nav-signout" type="button" onClick={handleSignOut} disabled={signingOut} data-testid="sign-out">
              {signingOut ? 'Signing out…' : 'Sign out'}
            </button>
          </>
        ) : (
          <>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/login" data-testid="nav-login">Sign in</NavLink>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/signup" data-testid="nav-signup">Create account</NavLink>
          </>
        )}
      </nav>
    </header>
  );
}

function ProtectedWorkspace() {
  const { isLoading } = useAuth();
  return (
    <ProtectedRoute isLoading={isLoading}>
      <Routes>
        <Route path="/jobs" element={<JobList />} />
        <Route path="/jobs/:jobId" element={<JobDetail />} />
      </Routes>
    </ProtectedRoute>
  );
}

function AppRoutes() {
  return (
    <>
      <AppHeader />
      <main className="app-main">
        <Routes>
          <Route path="/" element={<Navigate to="/jobs" replace />} />
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />
          <Route path="/password-reset" element={<PasswordReset />} />
          <Route path="/jobs/*" element={<ProtectedWorkspace />} />
          <Route path="*" element={<Navigate to="/jobs" replace />} />
        </Routes>
      </main>
      <footer className="app-footer"><span>Deckforge presentation workspace</span></footer>
    </>
  );
}

export default function App() {
  return (
    <BrowserRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </BrowserRouter>
  );
}

export { ArtifactReview, BriefForm, FactReview, SourceUpload, StorylineReview };
