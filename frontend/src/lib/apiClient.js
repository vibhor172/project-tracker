const BASE_URL = import.meta.env.VITE_API_BASE_URL || "/api/v1";
const TOKEN_KEY = "auth_token";

export function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

export function setToken(token) {
  if (token) localStorage.setItem(TOKEN_KEY, token);
  else localStorage.removeItem(TOKEN_KEY);
}

export class ApiClientError extends Error {
  constructor(status, body) {
    super(body.message);
    this.code = body.code;
    this.status = status;
  }
}

async function request(path, options = {}) {
  const { method = "GET", body, auth = true } = options;
  const headers = {};
  if (body !== undefined) headers["Content-Type"] = "application/json";
  if (auth) {
    const token = getToken();
    if (token) headers["Authorization"] = `Bearer ${token}`;
  }

  const res = await fetch(`${BASE_URL}${path}`, {
    method,
    headers,
    body: body !== undefined ? JSON.stringify(body) : undefined,
  });

  if (res.status === 401) setToken(null);

  if (!res.ok) {
    let payload = { code: "error", message: res.statusText };
    try {
      payload = await res.json();
    } catch {
      /* keep default */
    }
    throw new ApiClientError(res.status, payload);
  }

  if (res.status === 204) return undefined;
  return res.json();
}

export const apiClient = {
  get: (path) => request(path),
  post: (path, body, auth = true) => request(path, { method: "POST", body, auth }),
  patch: (path, body) => request(path, { method: "PATCH", body }),
  delete: (path) => request(path, { method: "DELETE" }),
};
