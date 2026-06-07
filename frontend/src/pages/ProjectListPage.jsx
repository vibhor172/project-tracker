import { useState } from "react";
import { Button } from "../components/Button";
import { Modal } from "../components/Modal";
import { EmptyState, ErrorState, LoadingState, StatusBadge } from "../components/States";
import { ApiClientError } from "../lib/apiClient";
import { ProjectForm } from "../features/projects/ProjectForm";
import {
  useCreateProject,
  useDeleteProject,
  useProjects,
  useUpdateProject,
} from "../features/projects/hooks";

export function ProjectListPage() {
  const { data, isLoading, isError, refetch } = useProjects();
  const createProject = useCreateProject();
  const updateProject = useUpdateProject();
  const deleteProject = useDeleteProject();

  const [creating, setCreating] = useState(false);
  const [editing, setEditing] = useState(null);
  const [formError, setFormError] = useState("");

  function closeModals() {
    setCreating(false);
    setEditing(null);
    setFormError("");
  }

  async function handleCreate(input) {
    setFormError("");
    try {
      await createProject.mutateAsync(input);
      closeModals();
    } catch (err) {
      setFormError(err instanceof ApiClientError ? err.message : "Failed to create project.");
    }
  }

  async function handleUpdate(input) {
    if (!editing) return;
    setFormError("");
    try {
      await updateProject.mutateAsync({ id: editing.id, input });
      closeModals();
    } catch (err) {
      setFormError(err instanceof ApiClientError ? err.message : "Failed to update project.");
    }
  }

  async function handleDelete(project) {
    if (!window.confirm(`Delete "${project.name}"? This cannot be undone.`)) return;
    await deleteProject.mutateAsync(project.id);
  }

  return (
    <div className="flex flex-col gap-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Projects</h1>
          <p className="text-sm text-slate-500">Manage all your projects</p>
        </div>
        <Button onClick={() => setCreating(true)}>+ New project</Button>
      </div>

      {isLoading ? (
        <LoadingState />
      ) : isError || !data ? (
        <ErrorState message="Failed to load projects." onRetry={() => refetch()} />
      ) : data.items.length === 0 ? (
        <EmptyState
          title="No projects yet"
          description="Create your first project to get started."
          action={<Button onClick={() => setCreating(true)}>+ New project</Button>}
        />
      ) : (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white">
          <table className="w-full text-left text-sm">
            <thead className="border-b border-slate-200 bg-slate-50 text-xs uppercase text-slate-500">
              <tr>
                <th className="px-5 py-3">Name</th>
                <th className="hidden px-5 py-3 md:table-cell">Description</th>
                <th className="px-5 py-3">Status</th>
                <th className="px-5 py-3 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200">
              {data.items.map((p) => (
                <tr key={p.id} className="hover:bg-slate-50">
                  <td className="px-5 py-3 font-medium text-slate-900">{p.name}</td>
                  <td className="hidden max-w-xs truncate px-5 py-3 text-slate-500 md:table-cell">
                    {p.description || "—"}
                  </td>
                  <td className="px-5 py-3">
                    <StatusBadge status={p.status} />
                  </td>
                  <td className="px-5 py-3">
                    <div className="flex justify-end gap-2">
                      <Button variant="ghost" onClick={() => setEditing(p)}>
                        Edit
                      </Button>
                      <Button
                        variant="ghost"
                        className="text-red-600 hover:bg-red-50"
                        onClick={() => handleDelete(p)}
                      >
                        Delete
                      </Button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <Modal open={creating} title="New project" onClose={closeModals}>
        <ProjectForm
          submitting={createProject.isPending}
          error={formError}
          onSubmit={handleCreate}
          onCancel={closeModals}
        />
      </Modal>

      <Modal open={editing !== null} title="Edit project" onClose={closeModals}>
        {editing && (
          <ProjectForm
            initial={editing}
            submitting={updateProject.isPending}
            error={formError}
            onSubmit={handleUpdate}
            onCancel={closeModals}
          />
        )}
      </Modal>
    </div>
  );
}
