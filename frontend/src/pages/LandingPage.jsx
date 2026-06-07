import { Link } from "react-router-dom";
import { useAuth } from "../features/auth/AuthContext";

const features = [
  { title: "Track projects", body: "Create, edit, archive, and organize all your work in one place." },
  { title: "At-a-glance metrics", body: "A dashboard that summarizes active and archived projects instantly." },
  { title: "Secure by default", body: "JWT auth with owner-scoped access — you only ever see your own data." },
];

export function LandingPage() {
  const { isAuthenticated } = useAuth();
  return (
    <div>
      <section className="bg-gradient-to-b from-brand-50 to-white">
        <div className="mx-auto max-w-4xl px-4 py-24 text-center">
          <h1 className="text-4xl font-bold tracking-tight text-slate-900 sm:text-5xl">
            Your projects, beautifully organized
          </h1>
          <p className="mx-auto mt-4 max-w-2xl text-lg text-slate-600">
            A clean, fast dashboard to manage projects and see what matters — built on a
            production-grade FastAPI backend and a modern React frontend.
          </p>
          <div className="mt-8 flex justify-center gap-3">
            <Link
              to={isAuthenticated ? "/app" : "/register"}
              className="rounded-lg bg-brand-600 px-6 py-3 font-medium text-white hover:bg-brand-700"
            >
              {isAuthenticated ? "Open dashboard" : "Get started free"}
            </Link>
            <Link
              to="/login"
              className="rounded-lg border border-slate-300 bg-white px-6 py-3 font-medium text-slate-700 hover:bg-slate-50"
            >
              Sign in
            </Link>
          </div>
        </div>
      </section>
      <section className="mx-auto max-w-6xl px-4 py-16">
        <div className="grid gap-6 md:grid-cols-3">
          {features.map((f) => (
            <div key={f.title} className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
              <h3 className="font-semibold text-slate-900">{f.title}</h3>
              <p className="mt-2 text-sm text-slate-600">{f.body}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
