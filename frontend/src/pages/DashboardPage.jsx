import { Link } from "react-router-dom";
import { StatCard } from "../components/Card";
import { EmptyState, ErrorState, LoadingState, StatusBadge } from "../components/States";
import { useDashboardSummary } from "../features/dashboard/hooks";

export function DashboardPage() {
  const { data, isLoading, isError, refetch } = useDashboardSummary();

  if (isLoading) return <LoadingState />;
  if (isError || !data) return <ErrorState message="Failed to load dashboard." onRetry={() => refetch()} />;

  return (
    <div className="flex flex-col gap-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Dashboard</h1>
        <p className="text-sm text-slate-500">Overview of your projects</p>
      </div>

      <div className="grid gap-4 sm:grid-cols-3">
        <StatCard label="Total projects" value={data.totalProjects} />
        <StatCard label="Active" value={data.activeProjects} />
        <StatCard label="Archived" value={data.archivedProjects} />
      </div>

      <div>
        <div className="mb-3 flex items-center justify-between">
          <h2 className="text-lg font-semibold text-slate-900">Recent projects</h2>
          <Link to="/app/projects" className="text-sm font-medium text-brand-600 hover:underline">
            View all
          </Link>
        </div>
        {data.recentProjects.length === 0 ? (
          <EmptyState
            title="No projects yet"
            description="Create your first project to get started."
            action={
              <Link
                to="/app/projects"
                className="rounded-lg bg-brand-600 px-4 py-2 text-sm font-medium text-white hover:bg-brand-700"
              >
                Go to projects
              </Link>
            }
          />
        ) : (
          <ul className="divide-y divide-slate-200 rounded-xl border border-slate-200 bg-white">
            {data.recentProjects.map((p) => (
              <li key={p.id} className="flex items-center justify-between px-5 py-3">
                <div>
                  <p className="font-medium text-slate-900">{p.name}</p>
                  {p.description && <p className="text-sm text-slate-500">{p.description}</p>}
                </div>
                <StatusBadge status={p.status} />
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
