import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { apiLogin, apiMe, apiLogout } from "./api";
import type { User } from "./api";

function Login({ onAuthed }: { onAuthed: () => void }) {
  const [u, setU] = useState<string>("");
  const [p, setP] = useState<string>("");
  const [e, setE] = useState<string>("");

  const submit = async (ev: React.FormEvent) => {
    ev.preventDefault();
    setE("");
    try {
      await apiLogin(u, p);
      onAuthed();
    } catch {
      setE("Credenciales inválidas");
    }
  };

  return (
    <div className="container" style={{ maxWidth: 480 }}>
      <h1>Entrar</h1>
      {e && <p style={{ color: "crimson" }}>{e}</p>}
      <form onSubmit={submit}>
        <input placeholder="usuario" value={u} onChange={(e) => setU(e.target.value)} />
        <input placeholder="contraseña" type="password" value={p} onChange={(e) => setP(e.target.value)} />
        <button type="submit">Ingresar</button>
      </form>
      <p>Demo: admin / admin123</p>
    </div>
  );
}

function Dashboard({ user, onExit }: { user: User; onExit: () => void }) {
  return (
    <div className="container">
      <h1>Bienvenido, {user.name}</h1>
      <button onClick={onExit}>Salir</button>
    </div>
  );
}

function App() {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  const load = async () => {
    try {
      const me = await apiMe();
      setUser(me);
    } catch {
      setUser(null);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void load();
  }, []);

  if (loading) return <div className="container">Cargando…</div>;
  if (!user) return <Login onAuthed={load} />;
  return <Dashboard user={user} onExit={async () => { await apiLogout(); setUser(null); }} />;
}

createRoot(document.getElementById("app")!).render(<App />);
