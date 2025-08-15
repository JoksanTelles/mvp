const API = import.meta.env.VITE_API_ORIGIN || "http://localhost:8080"; // usa mismo origen (admin.localhost:8080) o ""

export async function apiLogin(username: string, password: string) {
  const r = await fetch(`${API}/api/auth/login`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    credentials: "include",
    body: JSON.stringify({username, password})
  });
  if (!r.ok) throw new Error("login failed");
  return r.json() as Promise<{ ok: boolean }>;
}

export type User = { username: string; name: string };

export async function apiMe() {
  const r = await fetch(`/api/auth/me`, { credentials: "include" });
  if (!r.ok) throw new Error("unauth");
  return r.json() as Promise<{ username: string; name: string }>;
}
export async function apiLogout() {
  await fetch(`/api/auth/logout`, { method: "POST", credentials: "include" });
}
