import { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import { getAccessToken, logout as apiLogout, refreshSession, setAccessToken, setUnauthorizedHandler } from '../services/api';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [isLoading, setIsLoading] = useState(true);
  const [sessionVersion, setSessionVersion] = useState(0);

  useEffect(() => {
    let active = true;
    setUnauthorizedHandler(() => {
      setAccessToken(null);
      if (active) {
        setSessionVersion((version) => version + 1);
        setIsLoading(false);
      }
    });

    refreshSession()
      .catch(() => {
        setAccessToken(null);
      })
      .finally(() => {
        if (active) setIsLoading(false);
      });

    return () => {
      active = false;
      setUnauthorizedHandler(null);
    };
  }, []);

  const signOut = useCallback(async () => {
    try {
      await apiLogout();
    } finally {
      setAccessToken(null);
      setSessionVersion((version) => version + 1);
    }
  }, []);

  const value = useMemo(() => ({
    isLoading,
    isAuthenticated: Boolean(getAccessToken()),
    sessionVersion,
    signOut
  }), [isLoading, sessionVersion, signOut]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used inside AuthProvider.');
  return context;
}
