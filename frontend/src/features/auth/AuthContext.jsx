import { createContext, useContext, useEffect, useMemo, useState } from "react";
import { apiClient, getToken, setToken } from "../../lib/apiClient";

const AuthContext = createContext(undefined);

export function AuthProvider({ children }) {
  const [user, setUserState] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    async function bootstrap() {
      if (!getToken()) {
        setLoading(false);
        return;
      }
      try {
        const me = await apiClient.get("/auth/me");
        if (active) setUserState(me);
      } catch {
        setToken(null);
      } finally {
        if (active) setLoading(false);
      }
    }
    void bootstrap();
    return () => {
      active = false;
    };
  }, []);

  async function login(email, password) {
    const res = await apiClient.post("/auth/login", { email, password }, false);
    setToken(res.accessToken);
    const me = await apiClient.get("/auth/me");
    setUserState(me);
  }

  async function register(email, fullName, password) {
    await apiClient.post("/auth/register", { email, fullName, password }, false);
    await login(email, password);
  }

  function logout() {
    setToken(null);
    setUserState(null);
  }

  const value = useMemo(
    () => ({
      user,
      loading,
      isAuthenticated: user !== null,
      login,
      register,
      logout,
      setUser: setUserState,
    }),
    [user, loading],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
